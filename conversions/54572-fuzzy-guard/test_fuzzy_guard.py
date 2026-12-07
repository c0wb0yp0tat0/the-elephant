"""Cold tests for fuzzy-guard (issue #54572, fix PR #54575).

Covers:
1. The standalone pure-stdlib core (`fuzzy_guard_core.py`) extracted from
   PR #54575, including the exact `#54572` `audit_log` vs `validate` canary.
2. Indentation and blank-line preservation in `_norm()`, including leading
   whitespace-only lines.
3. Explicit counterexamples proving what the 0.90 character-ratio floor
   CANNOT catch (short polarity/operator flips, single-line dedents in
   multi-line blocks, NFKC-equivalent string literals, inner horizontal
   whitespace in string literals) — and proving that the live
   `pre_tool_call` preflight hook (`preflight_patch_call`) BLOCKS every
   single one of them when applied against a file containing the opposite
   version.
4. Package-relative imports (`__init__.py` -> `.hermes_adapter` ->
   `.fuzzy_guard_core`) loaded via `importlib` without relying on flat
   `sys.path` imports.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

PLUGIN_DIR = Path(__file__).resolve().parent


def _load_plugin_package(pkg_name: str = "fuzzy_guard_cold_pkg"):
    """Load the plugin directory as a real package (mirroring Hermes's loader)."""
    for key in list(sys.modules):
        if key == pkg_name or key.startswith(f"{pkg_name}."):
            del sys.modules[key]
    spec = importlib.util.spec_from_file_location(
        pkg_name,
        PLUGIN_DIR / "__init__.py",
        submodule_search_locations=[str(PLUGIN_DIR)],
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[pkg_name] = module
    spec.loader.exec_module(module)
    return module


_PKG = _load_plugin_package()
_CORE = sys.modules[f"{_PKG.__name__}.fuzzy_guard_core"]
_ADAPTER = sys.modules[f"{_PKG.__name__}.hermes_adapter"]

FUZZY_CONTENT_FLOOR = _CORE.FUZZY_CONTENT_FLOOR
SIMILARITY_STRATEGIES = _CORE.SIMILARITY_STRATEGIES
_norm = _CORE._norm
guard_matches = _CORE.guard_matches
normalized_similarity = _CORE.normalized_similarity
apply_guard = _ADAPTER.apply_guard
preflight_patch_call = _ADAPTER.preflight_patch_call
on_pre_tool_call = _PKG.on_pre_tool_call


WRONG_REGION_CONTENT = (
    "def handler(request):\n"
    "    audit_log(request.user_id)\n"
    "    return process(request)\n"
)

WRONG_REGION_OLD = (
    "def handler(request):\n"
    "    validate(request.token)\n"
    "    return process(request)"
)


# --- Package loading & strict relative imports ---


def test_package_loads_with_strict_relative_imports_without_sys_path(monkeypatch):
    """Loading as a package works with PLUGIN_DIR absent from sys.path and no flat modules."""
    plugin_strs = {str(PLUGIN_DIR), str(PLUGIN_DIR.resolve())}
    clean_path = [p for p in sys.path if p not in plugin_strs]
    monkeypatch.setattr(sys, "path", clean_path)
    for flat_name in ("fuzzy_guard_core", "hermes_adapter"):
        monkeypatch.delitem(sys.modules, flat_name, raising=False)

    assert str(PLUGIN_DIR) not in sys.path
    assert str(PLUGIN_DIR.resolve()) not in sys.path

    pkg_name = "fuzzy_guard_isolated_relimport_pkg"
    try:
        pkg = _load_plugin_package(pkg_name)
        assert callable(pkg.register)
        assert callable(pkg.on_pre_tool_call)
        assert callable(pkg.preflight_patch_call)
        assert callable(pkg.apply_guard)
        assert "fuzzy_guard_core" not in sys.modules
        assert "hermes_adapter" not in sys.modules
    finally:
        for key in list(sys.modules):
            if key == pkg_name or key.startswith(f"{pkg_name}."):
                sys.modules.pop(key, None)


# --- Standalone PR #54575 core (fuzzy_guard_core) ---


def test_wrong_region_block_anchor_rejected():
    # Simulate block_anchor having matched the whole block (first/last lines
    # shared, middle different) — the exact #54572 bug scenario.
    matches = [(0, len(WRONG_REGION_CONTENT))]
    survivors = guard_matches("block_anchor", matches, WRONG_REGION_CONTENT, WRONG_REGION_OLD)
    assert survivors == [], f"wrong-region match survived: {survivors}"
    assert apply_guard("block_anchor", matches, WRONG_REGION_CONTENT, WRONG_REGION_OLD) == []


def test_wrong_region_context_aware_rejected():
    matches = [(0, len(WRONG_REGION_CONTENT))]
    survivors = guard_matches("context_aware", matches, WRONG_REGION_CONTENT, WRONG_REGION_OLD)
    assert survivors == [], f"wrong-region match survived: {survivors}"


def test_legitimate_whitespace_drift_still_passes_core():
    # Same text, only indentation drifted — survives the PR #54575 core floor.
    content = "def foo():\n    x = 1\n    y = 2\n    return x + y\n"
    old = "def foo():\n  x = 1\n  y = 2\n  return x + y"
    matches = [(0, len(content))]
    survivors = guard_matches("block_anchor", matches, content, old)
    assert len(survivors) == 1, f"legitimate drift rejected: {survivors}"


def test_unicode_form_drift_still_passes_core():
    # NFKC normalization: full-width vs half-width passes the PR #54575 core floor.
    content = "def f():\n    return 'ＡＢＣ'\n"
    old = "def f():\n    return 'ABC'"
    matches = [(0, len(content))]
    survivors = guard_matches("context_aware", matches, content, old)
    assert len(survivors) == 1, f"unicode drift rejected: {survivors}"


def test_non_similarity_strategy_untouched():
    # Exact-match strategies must not be filtered at all.
    matches = [(0, 10)]
    survivors = guard_matches("exact", matches, "x" * 10, "y" * 10)
    assert survivors == matches


def test_similarity_floor_value():
    assert 0.0 <= normalized_similarity("a", "b") < FUZZY_CONTENT_FLOOR
    assert normalized_similarity("same text here", "same text here") >= FUZZY_CONTENT_FLOOR


def test_autojunk_off_long_similar_strings():
    a = "x" + "a" * 1000
    b = "y" + "a" * 1000
    score = normalized_similarity(a, b)
    assert score > 0.99  # used to score 0.0 via autojunk on 1000-char runs


# --- Leading indentation + blank-line regressions ---


def test_first_line_indentation_preserved_across_blank_lines():
    """Leading blank lines (empty or whitespace-only) strip without losing first-line indent."""
    with_empty_blank = "\n    tick()\nreset()\n\n"
    with_ws_blank = "   \n    tick()\nreset()\n  \n"
    unindented = "tick()\nreset()"

    assert _norm(with_empty_blank) == "    tick()\nreset()"
    assert _norm(with_ws_blank) == "    tick()\nreset()"
    assert _norm(with_ws_blank) == _norm(with_empty_blank)
    assert normalized_similarity(with_empty_blank, unindented) < 1.0
    assert normalized_similarity(with_ws_blank, unindented) < 1.0


# --- Honest counterexamples: limits of the 0.90 char-ratio floor vs preflight hook ---


SIX_LINE_IF_OK = (
    "def handle(ok, item):\n"
    "    if ok:\n"
    "        audit_event(item)\n"
    "        commit_item(item)\n"
    "        notify_user(item)\n"
    "        return True\n"
)

SIX_LINE_IF_NOT_OK = SIX_LINE_IF_OK.replace("if ok:", "if not ok:")

SIX_LINE_EQ_2 = (
    "def handle(ok, item):\n"
    "    if ok == 2:\n"
    "        audit_event(item)\n"
    "        commit_item(item)\n"
    "        notify_user(item)\n"
    "        return True\n"
)

SIX_LINE_NE_2 = SIX_LINE_EQ_2.replace("if ok == 2:", "if ok != 2:")

DEDENT_IN_BLOCK = "if ok:\n    log()\n    transfer()\n"
DEDENT_OUT_OF_BLOCK = "if ok:\n    log()\ntransfer()\n"

NFKC_SUPERSCRIPT_FILE = 'LABEL = "x²"\n'
NFKC_SUPERSCRIPT_OLD = 'LABEL = "x2"\n'

NFKC_FULLWIDTH_FILE = 'CODE = "Ａ１"\n'
NFKC_FULLWIDTH_OLD = 'CODE = "A1"\n'

LITERAL_SPACE_FILE = 'MSG = "a  b"\n'
LITERAL_SPACE_OLD = 'MSG = "a b"\n'


def test_counterexample_polarity_flip_clears_char_ratio_floor():
    """Documented limit: `if ok:` vs `if not ok:` in a 6-line block clears 0.90."""
    score = normalized_similarity(SIX_LINE_IF_OK, SIX_LINE_IF_NOT_OK)
    assert score >= FUZZY_CONTENT_FLOOR
    matches = [(0, len(SIX_LINE_IF_OK))]
    assert guard_matches("block_anchor", matches, SIX_LINE_IF_OK, SIX_LINE_IF_NOT_OK) == matches


def test_counterexample_operator_flip_clears_char_ratio_floor():
    """Documented limit: `if ok == 2:` vs `if ok != 2:` in a 6-line block clears 0.90."""
    score = normalized_similarity(SIX_LINE_EQ_2, SIX_LINE_NE_2)
    assert score >= FUZZY_CONTENT_FLOOR
    matches = [(0, len(SIX_LINE_EQ_2))]
    assert guard_matches("block_anchor", matches, SIX_LINE_EQ_2, SIX_LINE_NE_2) == matches


def test_counterexample_inner_dedent_below_one_but_clears_floor():
    """Documented limit: single-line dedent scores < 1.0, yet still clears 0.90."""
    score = normalized_similarity(DEDENT_IN_BLOCK, DEDENT_OUT_OF_BLOCK)
    assert score < 1.0
    assert score >= FUZZY_CONTENT_FLOOR
    matches = [(0, len(DEDENT_IN_BLOCK))]
    assert guard_matches("block_anchor", matches, DEDENT_IN_BLOCK, DEDENT_OUT_OF_BLOCK) == matches


def test_counterexample_nfkc_string_literals_conflated_to_one():
    """Documented limit: NFKC conflates distinct string literals to score 1.0."""
    assert normalized_similarity('"x²"', '"x2"') == 1.0
    assert normalized_similarity('"Ａ１"', '"A1"') == 1.0


def test_counterexample_string_literal_inner_whitespace_conflated_to_one():
    """Documented limit: horizontal-space folding conflates `"a  b"` and `"a b"` to 1.0."""
    assert normalized_similarity('"a  b"', '"a b"') == 1.0


@pytest.mark.parametrize(
    "name,file_content,old_string",
    [
        ("first-line-indent-empty-blank", "tick()\nreset()\n", "\n    tick()\nreset()\n\n"),
        ("first-line-indent-ws-blank", "tick()\nreset()\n", "   \n    tick()\nreset()\n  \n"),
        ("first-line-indent-in-block", "if ok:\n    tick()\nreset()\n", "if ok:\ntick()\nreset()\n"),
        ("polarity-flip-if-ok", SIX_LINE_IF_OK, SIX_LINE_IF_NOT_OK),
        ("operator-flip-eq-ne", SIX_LINE_EQ_2, SIX_LINE_NE_2),
        ("inner-block-dedent", DEDENT_IN_BLOCK, DEDENT_OUT_OF_BLOCK),
        ("nfkc-superscript", NFKC_SUPERSCRIPT_FILE, NFKC_SUPERSCRIPT_OLD),
        ("nfkc-fullwidth", NFKC_FULLWIDTH_FILE, NFKC_FULLWIDTH_OLD),
        ("literal-inner-space", LITERAL_SPACE_FILE, LITERAL_SPACE_OLD),
        ("issue-54572-wrong-region", WRONG_REGION_CONTENT, WRONG_REGION_OLD),
    ],
)
def test_preflight_blocks_every_counterexample(tmp_path, name, file_content, old_string):
    """The live pre_tool_call preflight blocks EVERY counterexample above."""
    target = tmp_path / f"{name}.py"
    target.write_text(file_content, encoding="utf-8")

    directive = preflight_patch_call(
        "patch",
        {"path": str(target), "old_string": old_string, "new_string": "# replaced\n"},
    )
    assert isinstance(directive, dict), f"{name}: expected block directive, got {directive!r}"
    assert directive.get("action") == "block"
    assert isinstance(directive.get("message"), str) and directive["message"]
    assert "no exact match" in directive["message"]
    # Also verify __init__.on_pre_tool_call routes identically.
    assert on_pre_tool_call(
        tool_name="patch",
        args={"path": str(target), "old_string": old_string, "new_string": "# replaced\n"},
    ) == directive


# --- preflight_patch_call contract tests ---


def test_preflight_allows_exact_unique_match(tmp_path):
    target = tmp_path / "ok.py"
    target.write_text(WRONG_REGION_CONTENT, encoding="utf-8")
    assert preflight_patch_call(
        "patch",
        {
            "path": str(target),
            "old_string": "    audit_log(request.user_id)\n",
            "new_string": "    audit_log(request.user_id, strict=True)\n",
        },
    ) is None


def test_preflight_blocks_ambiguous_match_unless_replace_all(tmp_path):
    target = tmp_path / "dup.py"
    target.write_text("x = 1\ny = 2\nx = 1\n", encoding="utf-8")

    blocked = preflight_patch_call(
        "patch",
        {"path": str(target), "old_string": "x = 1", "new_string": "x = 2", "replace_all": False},
    )
    assert blocked is not None
    assert blocked["action"] == "block"
    assert "matched 2 locations" in blocked["message"]

    allowed = preflight_patch_call(
        "patch",
        {"path": str(target), "old_string": "x = 1", "new_string": "x = 2", "replace_all": True},
    )
    assert allowed is None


def test_preflight_passes_through_v4a_non_patch_and_unreadable(tmp_path):
    assert preflight_patch_call("read_file", {"path": str(tmp_path / "x.py")}) is None
    assert preflight_patch_call("patch", None) is None
    assert preflight_patch_call(
        "patch",
        {"patch": "*** Begin Patch\n*** Update File: a.py\n@@\n-a\n+b\n*** End Patch\n"},
    ) is None
    # Missing file -> pass through so Hermes's patch tool emits its native file error.
    assert preflight_patch_call(
        "patch",
        {"path": str(tmp_path / "missing.py"), "old_string": "a", "new_string": "b"},
    ) is None
    # Directory -> pass through.
    assert preflight_patch_call(
        "patch",
        {"path": str(tmp_path), "old_string": "a", "new_string": "b"},
    ) is None
    # Invalid UTF-8 -> pass through.
    bad_utf8 = tmp_path / "binary.bin"
    bad_utf8.write_bytes(b"\xff\xfe\x00\x80")
    assert preflight_patch_call(
        "patch",
        {"path": str(bad_utf8), "old_string": "a", "new_string": "b"},
    ) is None
