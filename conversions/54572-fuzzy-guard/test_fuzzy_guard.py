"""Cold tests for the wrong-region patch guard (issue #54572, fix PR #54575).

The exact reproduction from the issue: a file whose middle line is
audit_log(request.user_id); old_string names validate(request.token) which is
not in the file. Only the first and last lines are shared. The guard must
reject the match (empty survivors) so the caller falls through to no-match.
"""
from fuzzy_guard_core import guard_matches, normalized_similarity, SIMILARITY_STRATEGIES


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


def test_wrong_region_block_anchor_rejected():
    # Simulate block_anchor having matched the whole block (first/last lines
    # shared, middle different) — the exact bug scenario.
    matches = [(0, len(WRONG_REGION_CONTENT))]
    survivors = guard_matches("block_anchor", matches, WRONG_REGION_CONTENT, WRONG_REGION_OLD)
    assert survivors == [], f"wrong-region match survived: {survivors}"


def test_wrong_region_context_aware_rejected():
    matches = [(0, len(WRONG_REGION_CONTENT))]
    survivors = guard_matches("context_aware", matches, WRONG_REGION_CONTENT, WRONG_REGION_OLD)
    assert survivors == [], f"wrong-region match survived: {survivors}"


def test_legitimate_whitespace_drift_still_passes():
    # Same text, only indentation drifted — must survive the guard.
    content = "def foo():\n    x = 1\n    y = 2\n    return x + y\n"
    old = "def foo():\n  x = 1\n  y = 2\n  return x + y"
    matches = [(0, len(content))]
    survivors = guard_matches("block_anchor", matches, content, old)
    assert len(survivors) == 1, f"legitimate drift rejected: {survivors}"


def test_unicode_form_drift_still_passes():
    # NFKC normalization: full-width vs half-width should not block a real edit.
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
    assert 0.0 <= normalized_similarity("a", "b") < 0.90
    assert normalized_similarity("same text here", "same text here") >= 0.90


# --- Section 4 regressions: block semantics + autojunk ---

def test_dedent_out_of_block_is_not_identical():
    region = "if ok:\n    log()\n    transfer()"
    pattern = "if ok:\n    log()\ntransfer()"  # transfer() dedented out of the if
    from fuzzy_guard_core import normalized_similarity
    score = normalized_similarity(region, pattern)
    assert score < 1.0  # used to be exactly 1.0 (whitespace collapse); indentation structure is real signal now
    assert normalized_similarity("if ok:\n    log()\n    transfer()", "if ok:\n  log()\n  transfer()") >= 0.90  # legit whole-block re-indent still drifts through


def test_autojunk_off_long_similar_strings():
    from fuzzy_guard_core import normalized_similarity
    a = "x" + "a" * 1000
    b = "y" + "a" * 1000
    score = normalized_similarity(a, b)
    assert score > 0.99  # used to score 0.0 via autojunk on 1000-char runs


def test_global_reindent_still_passes_floor():
    from fuzzy_guard_core import normalized_similarity
    region = "if ok:\n    log()\n    transfer()"
    pattern = "if ok:\n  log()\n  transfer()"  # whole-block re-indent: legit drift
    assert normalized_similarity(region, pattern) >= 0.90


# --- Day-1 audit: measured known limits (documented, not gated on) ---

def test_known_limits_measured_char_ratio_scores():
    # Character-ratio similarity cannot distinguish inverted semantics. These
    # scores are the measured evidence; the fix is a transactional
    # guarded-patch design for write authorization, NOT this floor. Kept as
    # documentation-as-test so the numbers stay in view.
    from fuzzy_guard_core import normalized_similarity
    assert normalized_similarity("if ok:\n    a()\n    b()\n    c()\n    d()\n    e()\n",
                                 "if not ok:\n    a()\n    b()\n    c()\n    d()\n    e()\n") > 0.95  # measured 0.958
    assert normalized_similarity('"x²"', '"x2"') >= 0.99  # NFKC literal equivalence
    assert normalized_similarity('"a  b"', '"a b"') >= 0.99


def test_first_line_indentation_significant():
    from fuzzy_guard_core import normalized_similarity
    a = "\n    tick()\nreset()\n\n"
    b = "tick()\nreset()"
    assert normalized_similarity(a, b) < 1.0  # was 1.0 before the strip() fix
