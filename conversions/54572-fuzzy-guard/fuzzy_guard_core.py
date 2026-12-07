"""fuzzy_guard_core — pure-stdlib core for the wrong-region patch guard.

Zero host imports. This is the standalone, portable core extracted from the
fix in PR #54575 (issue #54572): reject fuzzy-match regions whose content
differs from old_string by more than formatting.

The bug: the patch tool's block_anchor / context_aware strategies accept a
region based on shared anchor lines even when the middle content is different,
so a patch can "succeed" while editing the wrong place. The guard requires the
matched region to be substantially the same text (unicode form and whitespace
runs normalized away), so legitimate reflow/indentation drift still passes but
a wrong-region match falls through to the no-match path.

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


def normalized_similarity(region: str, pattern: str) -> float:
    """Similarity of two strings ignoring unicode form and whitespace runs."""
    def _norm(s: str) -> str:
        return re.sub(r"\s+", " ", _unicode_normalize(s)).strip()
    return SequenceMatcher(None, _norm(region), _norm(pattern)).ratio()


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
