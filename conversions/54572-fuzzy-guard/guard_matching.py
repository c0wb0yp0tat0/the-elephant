"""Host-free patch matching. Similarity is advisory, never permission to write."""
from __future__ import annotations

import re
import unicodedata
from difflib import SequenceMatcher
from itertools import accumulate

FUZZY_CONTENT_FLOOR = 0.90


def _matching_windows(lines, pattern):
    """KMP over line tokens; yield overlapping starts in ascending order."""
    failure = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j and pattern[i] != pattern[j]:
            j = failure[j - 1]
        j += pattern[i] == pattern[j]
        failure[i] = j
    j = 0
    for i, token in enumerate(lines):
        while j and token != pattern[j]:
            j = failure[j - 1]
        j += token == pattern[j]
        if j == len(pattern):
            yield i + 1 - j
            j = failure[j - 1]


def _prefix(line: str) -> str:
    return line[:len(line) - len(line.lstrip(" \t"))]


def _indent_ranks(prefixes):
    widths = [len(p.expandtabs(4)) for p in prefixes]
    ranks = {width: rank for rank, width in enumerate(sorted(set(widths)))}
    return [ranks[w] for w in widths]


def _find_whitespace_only_matches_checked(
    content: str, old_string: str, new_string: str = ""
) -> tuple[list[tuple[int, int]], int]:
    """Return safe character spans and the count of unsafe host candidates."""
    old = [line.removesuffix("\r") for line in old_string.split("\n")]
    nonblank = [k for k, line in enumerate(old) if line.strip()]
    if not nonblank:
        return [], 0
    tokens = [line.strip(" \t") for line in old]
    prefixes = [_prefix(old[k]) for k in nonblank]
    base = prefixes[0]
    ranks = _indent_ranks(prefixes)
    replacement = [_prefix(line) for line in new_string.split("\n") if line.strip()]
    # A shifted base must transfer literally, without clamping or mixing tabs/spaces.
    source = prefixes + replacement
    movable = len(prefixes) > 1 and all(p.startswith(base) for p in source)
    kinds = set("".join(source))

    lines = content.split("\n")
    starts = None
    previous_end = collisions = 0
    matches = []
    for i in _matching_windows(map(str.strip, lines), list(map(str.strip, old))):
        if starts is None:
            starts = list(accumulate((len(line) + 1 for line in lines), initial=0))
        start, end = starts[i], starts[i + len(old)] - 1
        if start < previous_end:
            return [], 1
        previous_end = end
        window = [line.removesuffix("\r") for line in lines[i:i + len(old)]]
        if any(line.strip(" \t") != token for line, token in zip(window, tokens)):
            collisions += 1  # Host strips Unicode whitespace; only ASCII drift is safe.
            continue
        actual = [_prefix(window[k]) for k in nonblank]
        target = actual[0]
        if target == base:
            safe = _indent_ranks(actual) == ranks
        else:
            safe = (movable and len(kinds.union("".join(actual))) <= 1
                    and all(q == target + p[len(base):] for p, q in zip(prefixes, actual)))
        if safe:
            matches.append((start, end))
        else:
            collisions += 1
    return matches, collisions


def find_whitespace_only_matches(content: str, old_string: str) -> list[tuple[int, int]]:
    """Find disjoint, structure-preserving whole-line spans (character offsets)."""
    return _find_whitespace_only_matches_checked(content, old_string)[0]


def _norm(s: str) -> str:
    out = []
    for line in unicodedata.normalize("NFKC", s).splitlines():
        if not line.strip():
            out.append("")
            continue
        prefix = _prefix(line)
        body = re.sub(r"[ \t]+", " ", line[len(prefix):]).rstrip()
        out.append(prefix + body)
    return "\n".join(out).strip("\n")


def normalized_similarity(region: str, pattern: str) -> float:
    return SequenceMatcher(None, _norm(region), _norm(pattern), autojunk=False).ratio()


def similar_matches(matches: list[tuple[int, int]], content: str, old_string: str) -> list[tuple[int, int]]:
    return [(a, b) for a, b in matches
            if normalized_similarity(content[a:b], old_string) >= FUZZY_CONTENT_FLOOR]
