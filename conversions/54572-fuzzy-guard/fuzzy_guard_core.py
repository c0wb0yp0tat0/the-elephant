"""fuzzy_guard_core — pure-stdlib similarity floor for fuzzy text matching.

Zero host imports. Host-specific naming and integration points live in the
adapter layer; this core knows only strings and spans. It rejects regions
whose content differs from the intended pattern by more than formatting
(unicode form, whitespace runs; line-leading indentation preserved).

Known limit (measured, documented in the tests): character-ratio similarity
cannot distinguish inverted semantics (e.g. a negated condition) — a
transactional guarded-patch design is the replacement for any write
authorization decision, not this floor.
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

    Collapsing every whitespace run to one space erases Python block semantics:
    a statement dedented out of an ``if ok:`` block would score 1.0 against the
    original. Newlines and each line's leading indentation are preserved, so
    dedent/re-indent of a line is a real difference while global re-indents
    still pass under the 0.90 floor.
    """
    normalized = _unicode_normalize(s)
    out = []
    for line in normalized.splitlines():
        indent = re.match(r"[ \t]*", line).group(0)
        body = re.sub(r"[ \t]+", " ", line[len(indent):]).rstrip()
        out.append(indent + body)
    return "\n".join(out).strip("\n")  # keep the first line's leading indentation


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
