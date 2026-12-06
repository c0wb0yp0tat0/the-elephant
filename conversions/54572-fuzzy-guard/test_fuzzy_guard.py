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
