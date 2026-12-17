"""Budgeted reads + compaction stubs (probe)."""
from __future__ import annotations

import hashlib
from pathlib import Path


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def read_budget(path: Path, cursor: int = 0, budget: int = 2000) -> dict:
    if isinstance(cursor, bool) or not isinstance(cursor, int) or cursor < 0:
        raise ValueError("cursor must be a non-negative integer")
    if isinstance(budget, bool) or not isinstance(budget, int) or budget < 0:
        raise ValueError("budget must be a non-negative integer")
    text = Path(path).read_text(encoding="utf-8")
    chunk = text[cursor:cursor + budget]
    return {
        "text": chunk,
        "cursor": cursor,
        "next_cursor": cursor + len(chunk) if cursor + len(chunk) < len(text) else None,
        "total": len(text),
        "sha12": sha12(text),
    }


def make_stub(name: str, text: str) -> str:
    return f"[chain doc {name} sha256:{sha12(text)} — re-read with memory(action=\"read\", doc=\"{name}\")]"


def stub_matches(name: str, text: str, stub: str) -> bool:
    return stub == make_stub(name, text)
