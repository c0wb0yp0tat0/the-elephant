"""Failure-origin index with budgeted search (probe, SQLite FTS5)."""
from __future__ import annotations

import sqlite3


class FailureIndex:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE VIRTUAL TABLE failures USING fts5(signature, fix, owner, ref)")

    def add(self, signature: str, fix: str, owner: str, ref: str) -> None:
        self.db.execute("INSERT INTO failures(signature, fix, owner, ref) VALUES (?,?,?,?)", (signature, fix, owner, ref))
        self.db.commit()

    def search(self, query: str, budget: int = 3) -> list[dict]:
        rows = self.db.execute(
            "SELECT signature, fix, owner, ref FROM failures WHERE failures MATCH ? LIMIT ?",
            (query, budget),
        ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]

    def lookup(self, signature: str) -> list[dict]:
        rows = self.db.execute(
            "SELECT signature, fix, owner, ref FROM failures WHERE signature = ?", (signature,)
        ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]
