"""Real Hermes host integration tests for the fuzzy-guard plugin.

Validates, loads, and dispatches `pre_tool_call` hooks through an actual
pinned checkout of `NousResearch/hermes-agent` (pointed to by
`HERMES_AGENT_ROOT`) — no mocks.

- When `HERMES_AGENT_ROOT` is unset (e.g. cold offline runs inside
  `kernel-run.sh`), these tests skip explicitly.
- When `HERMES_AGENT_ROOT` is set (as in `.github/workflows/tests.yml`),
  missing or broken Hermes paths fail hard so CI can never silently skip.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

PLUGIN_DIR = Path(__file__).resolve().parent


def _require_hermes_root() -> Path:
    raw = os.environ.get("HERMES_AGENT_ROOT", "").strip()
    if not raw:
        pytest.skip("HERMES_AGENT_ROOT not set")
    root = Path(raw).resolve()
    assert root.is_dir(), f"HERMES_AGENT_ROOT does not exist: {root}"
    assert (root / "hermes_cli" / "plugin_validate.py").is_file(), (
        f"HERMES_AGENT_ROOT missing hermes_cli/plugin_validate.py: {root}"
    )
    assert (root / "hermes_cli" / "plugins.py").is_file(), (
        f"HERMES_AGENT_ROOT missing hermes_cli/plugins.py: {root}"
    )
    root_str = str(root)
    if root_str not in sys.path:
        sys.path.insert(0, root_str)
    return root


def _isolate_sys_path_and_modules(monkeypatch) -> None:
    """Ensure PLUGIN_DIR is NOT on sys.path and no flat helper modules are cached."""
    plugin_strs = {str(PLUGIN_DIR), str(PLUGIN_DIR.resolve())}
    clean_path = [p for p in sys.path if p not in plugin_strs]
    monkeypatch.setattr(sys, "path", clean_path)
    for flat_name in ("fuzzy_guard_core", "hermes_adapter"):
        monkeypatch.delitem(sys.modules, flat_name, raising=False)
    assert str(PLUGIN_DIR) not in sys.path
    assert str(PLUGIN_DIR.resolve()) not in sys.path


def test_real_hermes_validate_plugin_dir(tmp_path, monkeypatch):
    """Run Hermes's real `validate_plugin_dir` admission checks against PLUGIN_DIR."""
    _require_hermes_root()
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "hermes_home"))

    from hermes_cli.plugin_validate import validate_plugin_dir

    report = validate_plugin_dir(PLUGIN_DIR)
    assert report.ok is True, f"validate_plugin_dir failed: {report.failures}"
    assert report.failures == []
    assert report.warnings == [], f"unexpected validation warnings: {report.warnings}"

    passed_checks = {name for name, ok, _detail in report.checks if ok}
    for required in ("manifest", "loadable", "capability probe", "declared hooks", "security scan"):
        assert required in passed_checks, f"missing expected check {required!r} in {report.checks}"


def test_real_hermes_plugin_manager_loads_without_sys_path(tmp_path, monkeypatch):
    """Load PLUGIN_DIR via Hermes's real manifest parser + PluginManager._load_plugin."""
    _require_hermes_root()
    _isolate_sys_path_and_modules(monkeypatch)
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "hermes_home"))

    import hermes_cli.plugins as plugins
    from hermes_cli.plugins_manifest import parse_manifest_file

    plugins._reset_plugin_managers_for_tests()
    try:
        manifest = parse_manifest_file(PLUGIN_DIR / "plugin.yaml", PLUGIN_DIR, "user", "")
        assert manifest is not None, "parse_manifest_file returned None"
        assert manifest.name == "fuzzy-guard"
        assert "pre_tool_call" in manifest.provides_hooks

        manager = plugins.get_plugin_manager()
        manager._discovered = True
        manager._load_plugin(manifest)

        loaded = manager._plugins[manifest.key]
        assert loaded.enabled is True, f"plugin failed to load: {loaded.error}"
        assert loaded.error is None
        assert loaded.load_failed is False
        assert "pre_tool_call" in loaded.hooks_registered
        assert manager.has_hook("pre_tool_call") is True
        # Confirm flat imports were never silently pulled in.
        assert "fuzzy_guard_core" not in sys.modules
        assert "hermes_adapter" not in sys.modules
    finally:
        plugins._reset_plugin_managers_for_tests()


def test_real_hermes_pre_tool_call_directive_dispatch(tmp_path, monkeypatch):
    """Dispatch real `pre_tool_call` hooks through Hermes's directive evaluator."""
    _require_hermes_root()
    _isolate_sys_path_and_modules(monkeypatch)
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "hermes_home"))

    import hermes_cli.plugins as plugins
    from hermes_cli.plugins_manifest import parse_manifest_file

    target = tmp_path / "handler.py"
    target.write_text(
        "def handler(request):\n"
        "    if ok:\n"
        "        audit_log(request.user_id)\n"
        "    return process(request)\n"
        "\n"
        "DUP = 1\n"
        "DUP = 1\n",
        encoding="utf-8",
    )

    plugins._reset_plugin_managers_for_tests()
    try:
        manifest = parse_manifest_file(PLUGIN_DIR / "plugin.yaml", PLUGIN_DIR, "user", "")
        assert manifest is not None
        manager = plugins.get_plugin_manager()
        manager._discovered = True
        manager._load_plugin(manifest)
        assert manager._plugins[manifest.key].enabled is True

        # 1. Exact unique old_string -> allowed
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(target),
                "old_string": "        audit_log(request.user_id)\n",
                "new_string": "        audit_log(request.user_id, strict=True)\n",
            },
        )
        assert (action, msg) == (None, None)

        # 2. Wrong-region old_string (#54572 audit_log vs validate) -> blocked
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(target),
                "old_string": (
                    "def handler(request):\n"
                    "    if ok:\n"
                    "        validate(request.token)\n"
                    "    return process(request)\n"
                ),
                "new_string": "# replaced\n",
            },
        )
        assert action == "block"
        assert isinstance(msg, str) and "[fuzzy-guard]" in msg and "no exact match" in msg

        # 3. Semantic polarity inversion (`if ok:` vs `if not ok:`) -> blocked
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(target),
                "old_string": (
                    "def handler(request):\n"
                    "    if not ok:\n"
                    "        audit_log(request.user_id)\n"
                    "    return process(request)\n"
                ),
                "new_string": "# replaced\n",
            },
        )
        assert action == "block"
        assert isinstance(msg, str) and "[fuzzy-guard]" in msg

        # 4. Ambiguous old_string (count > 1, replace_all=False) -> blocked
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(target),
                "old_string": "DUP = 1",
                "new_string": "DUP = 2",
                "replace_all": False,
            },
        )
        assert action == "block"
        assert isinstance(msg, str) and "matched 2 locations" in msg

        # 5. replace_all=True with count > 1 -> allowed
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(target),
                "old_string": "DUP = 1",
                "new_string": "DUP = 2",
                "replace_all": True,
            },
        )
        assert (action, msg) == (None, None)

        # 6. V4A multi-file patch -> explicitly passed through
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {"patch": "*** Begin Patch\n*** Update File: foo.py\n@@\n-a\n+b\n*** End Patch\n"},
        )
        assert (action, msg) == (None, None)

        # 7. Non-patch tool -> untouched
        action, msg = plugins.get_pre_tool_call_directive(
            "read_file",
            {"path": str(target)},
        )
        assert (action, msg) == (None, None)

        # 8. Unreadable / missing file -> passed through for native host error
        action, msg = plugins.get_pre_tool_call_directive(
            "patch",
            {
                "path": str(tmp_path / "nonexistent.py"),
                "old_string": "x",
                "new_string": "y",
            },
        )
        assert (action, msg) == (None, None)
    finally:
        plugins._reset_plugin_managers_for_tests()
