"""Failure-origin index with budgeted search (probe, SQLite FTS5)."""
from __future__ import annotations

import re
import sqlite3

_FTS_TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_.]*|[0-9]+")


def fts5_phrase_query(signature: str) -> str:
    """Plain-text signature -> FTS5 MATCH query of double-quoted phrase literals.

    A raw signature passed to MATCH is parsed as FTS5 query syntax: ':' becomes
    a column filter, '.' a syntax error, '-' / quotes become operators. Each
    token is quoted as a phrase literal (embedded quotes doubled), so the
    search matches what the text says. Returns '' when nothing is matchable.
    """
    tokens = _FTS_TOKEN.findall(signature)
    return " AND ".join('"' + t.replace('"', '""') + '"' for t in tokens)


class FailureIndex:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE VIRTUAL TABLE failures USING fts5(signature, fix, owner, ref)")

    def add(self, signature: str, fix: str, owner: str, ref: str) -> None:
        self.db.execute("INSERT INTO failures(signature, fix, owner, ref) VALUES (?,?,?,?)", (signature, fix, owner, ref))
        self.db.commit()

    def search(self, query: str, budget: int = 3) -> list[dict]:
        q = fts5_phrase_query(query)
        if not q:
            return []
        rows = self.db.execute(
            "SELECT signature, fix, owner, ref FROM failures WHERE failures MATCH ? LIMIT ?",
            (q, budget),
        ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]

    def lookup(self, signature: str) -> list[dict]:
        rows = self.db.execute(
            "SELECT signature, fix, owner, ref FROM failures WHERE signature = ?", (signature,)
        ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]
