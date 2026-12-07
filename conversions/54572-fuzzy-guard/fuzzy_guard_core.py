"""fuzzy_guard_core — pure-stdlib core for the wrong-region patch guard.

Zero host imports. This is the standalone, portable core extracted from the
fix in PR #54575 (issue #54572): reject similarity-strategy fuzzy-match
regions whose content falls below the 0.90 character-ratio floor.

Honest scope of the 0.90 character-ratio floor (``guard_matches``):
- What it CAN catch: large wrong-region swaps where outer anchor lines match
  but the middle body differs substantially (such as issue #54572's
  ``audit_log(request.user_id)`` vs ``validate(request.token)``).
- What it CANNOT protect against:
  1. Single-token polarity or operator flips in multi-line blocks
     (``if ok:`` vs ``if not ok:``, ``if ok == 2:`` vs ``if ok != 2:``) — the
     normalized character ratio stays well above 0.90.
  2. Single-line dedents inside multi-line blocks (e.g. dedenting one
     statement out of an ``if ok:`` block) — preserving indentation makes the
     score drop below 1.0, yet a 4-space difference in a multi-line snippet
     still clears 0.90.
  3. NFKC-equivalent string literals (``"x²"`` vs ``"x2"``, ``"Ａ１"`` vs
     ``"A1"``) — NFKC folds them to identical normalized text (score 1.0).
  4. Inner horizontal whitespace inside string literals (``"a  b"`` vs
     ``"a b"``) — horizontal-run folding maps both to ``"a b"`` (score 1.0).

Because a character-ratio floor cannot safely authorize code edits against
those mutations, the live Hermes ``pre_tool_call`` plugin hook in
``hermes_adapter.preflight_patch_call`` does NOT rely on ``guard_matches``: it
enforces an exact-unique preflight on replace-mode ``patch`` calls before
Hermes's fuzzy fallback can run. ``guard_matches`` remains here as the
standalone PR #54575 in-core seam for callers patching ``tools/fuzzy_match.py``.

Author of the underlying fix: PR #54575 (fix(patch): reject wrong-region
matches in the fuzzy edit fallback). This file is the pure-stdlib extraction
of that fix, per the Q2 workflow: standalone core + thin adapters.
"""
from __future__ import annotations

import re
import unicodedata
from difflib import SequenceMatcher

# The two strategies that can accept a region whose content differs from
# old_string by more than formatting. They run only after every
# formatting-tolerant strategy has failed, so when they fire, old_string is
# not present except as an approximate shape.
SIMILARITY_STRATEGIES = frozenset({"block_anchor", "context_aware"})

# Require the matched region to be substantially the same text.
FUZZY_CONTENT_FLOOR = 0.90


def _unicode_normalize(s: str) -> str:
    return unicodedata.normalize("NFKC", s)


def _norm(s: str) -> str:
    """Normalize unicode form and horizontal runs, keep newlines + leading indentation.

    Blank or whitespace-only lines normalize to ``""`` so leading/trailing blank
    lines strip cleanly without losing the first non-empty line's leading
    indentation. Preserving each non-empty line's leading indentation ensures
    dedent/re-indent is a real difference (score < 1.0), though small dedents
    in multi-line blocks can still exceed ``FUZZY_CONTENT_FLOOR``.
    """
    normalized = _unicode_normalize(s)
    out = []
    for line in normalized.splitlines():
        if not line.strip():
            out.append("")
            continue
        indent = re.match(r"[ \t]*", line).group(0)
        body = re.sub(r"[ \t]+", " ", line[len(indent):]).rstrip()
        out.append(indent + body)
    return "\n".join(out).strip("\n")  # keep the first non-empty line's leading indentation


def normalized_similarity(region: str, pattern: str) -> float:
    """Similarity of two strings ignoring unicode form and horizontal runs."""
    return SequenceMatcher(None, _norm(region), _norm(pattern), autojunk=False).ratio()


def guard_matches(strategy_name: str, matches: list[tuple[int, int]],
                  content: str, old_string: str) -> list[tuple[int, int]]:
    """Drop similarity-strategy matches that are not substantially the same
    text as old_string. Returns the surviving matches (possibly empty)."""
    if strategy_name not in SIMILARITY_STRATEGIES:
        return matches
    return [
        (start, end) for (start, end) in matches
        if normalized_similarity(content[start:end], old_string) >= FUZZY_CONTENT_FLOOR
    ]
