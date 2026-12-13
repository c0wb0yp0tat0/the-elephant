"""fuzzy_guard_core — historical API for the host-free guard_matching algorithms.

**Advisory / PR #54575 reference similarity floor (``normalized_similarity``,
   ``guard_matches``):**
   **ADVISORY / PR #54575 REFERENCE ONLY — NEVER used as sole write
   authorization for code.** Retained here as the standalone pure-stdlib
   extraction of PR #54575 (issue #54572) for callers studying or patching
   ``tools/fuzzy_match.py``. Honest scope of the 0.90 character-ratio floor:
   - What it CAN catch: large wrong-region swaps where outer anchor lines match
     but the middle body differs substantially (such as issue #54572's
     ``audit_log(request.user_id)`` vs ``validate(request.token)``).
   - What it CANNOT protect against:
     1. Single-token polarity or operator flips in multi-line blocks
        (``if ok:`` vs ``if not ok:``, ``if ok == 2:`` vs ``if ok != 2:``) —
        the normalized character ratio stays well above 0.90.
     2. Single-line dedents inside multi-line blocks (e.g. dedenting one
        statement out of an ``if ok:`` block) — preserving indentation makes
        the score drop below 1.0, yet a 4-space difference in a multi-line
        snippet still clears 0.90.
     3. NFKC-equivalent string literals (``"x²"`` vs ``"x2"``, ``"Ａ１"`` vs
        ``"A1"``) — NFKC folds them to identical normalized text (score 1.0).
     4. Inner horizontal whitespace inside string literals (``"a  b"`` vs
        ``"a b"``) — horizontal-run folding maps both to ``"a b"`` (score 1.0).

"""
from __future__ import annotations

if __package__:
    from . import guard_matching as _matching
else:
    # File-based callers need not add the plugin directory to global sys.path.
    from importlib.util import module_from_spec, spec_from_file_location
    from pathlib import Path

    _spec = spec_from_file_location("guard_matching", Path(__file__).with_name("guard_matching.py"))
    assert _spec is not None and _spec.loader is not None
    _matching = module_from_spec(_spec)
    _spec.loader.exec_module(_matching)

FUZZY_CONTENT_FLOOR = _matching.FUZZY_CONTENT_FLOOR
normalized_similarity = _matching.normalized_similarity
similar_matches = _matching.similar_matches
find_whitespace_only_matches = _matching.find_whitespace_only_matches
_find_whitespace_only_matches_checked = _matching._find_whitespace_only_matches_checked
_norm = _matching._norm

# The two strategies that can accept a region whose content differs from
# old_string by more than formatting. They run only after every
# formatting-tolerant strategy has failed, so when they fire, old_string is
# not present except as an approximate shape.
SIMILARITY_STRATEGIES = frozenset({"block_anchor", "context_aware"})

def guard_matches(strategy_name: str, matches: list[tuple[int, int]],
                  content: str, old_string: str) -> list[tuple[int, int]]:
    """Advisory / PR #54575 reference filter for ``tools/fuzzy_match.py``.

    NEVER used as sole write authorization for code — the live ``pre_tool_call``
    plugin enforces exact-or-structure-preserving-whitespace-only preflight
    instead. Drops similarity-strategy matches below ``FUZZY_CONTENT_FLOOR``.
    """
    if strategy_name not in SIMILARITY_STRATEGIES:
        return matches
    return similar_matches(matches, content, old_string)
