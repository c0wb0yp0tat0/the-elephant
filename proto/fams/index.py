"""Failure-origin index with budgeted search (probe, SQLite FTS5)."""
from __future__ import annotations

import re
import sqlite3
import threading

_FTS_TOKEN = re.compile(r"[^\W_]\w*|\d+", re.UNICODE)


def fts5_phrase_query(signature: str) -> str:
    """Plain-text signature -> FTS5 MATCH query of double-quoted phrase literals."""
    if not isinstance(signature, str):
        raise TypeError("signature must be a str")
    tokens = _FTS_TOKEN.findall(signature)
    return " AND ".join('"' + t.replace('"', '""') + '"' for t in tokens)


class FailureIndex:
    """FTS5 failure index over ONE shared in-memory connection."""

    def __init__(self):
        self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._conn.execute("CREATE VIRTUAL TABLE failures USING fts5(signature, fix, owner, ref)")
        self._lock = threading.RLock()

    @property
    def db(self):
        return self._conn

    def add(self, signature: str, fix: str, owner: str, ref: str) -> None:
        for field_name, value in (("signature", signature), ("fix", fix), ("owner", owner), ("ref", ref)):
            if not isinstance(value, str):
                raise TypeError(f"{field_name} must be a str")
        with self._lock:
            try:
                self.db.execute(
                    "INSERT INTO failures(signature, fix, owner, ref) VALUES (?,?,?,?)",
                    (signature, fix, owner, ref),
                )
                self.db.commit()
            except BaseException:
                if self.db.in_transaction:
                    self.db.rollback()
                raise

    def search(self, query: str, budget: int = 3) -> list[dict]:
        if not isinstance(query, str):
            raise TypeError("query must be a str")
        if isinstance(budget, bool) or not isinstance(budget, int) or budget <= 0:
            return []
        q = fts5_phrase_query(query)
        if not q:
            return []
        with self._lock:
            rows = self.db.execute(
                "SELECT signature, fix, owner, ref FROM failures WHERE failures MATCH ? ORDER BY rowid LIMIT ?",
                (q, budget),
            ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]

    def lookup(self, signature: str) -> list[dict]:
        if not isinstance(signature, str):
            raise TypeError("signature must be a str")
        with self._lock:
            rows = self.db.execute(
                "SELECT signature, fix, owner, ref FROM failures WHERE signature = ? ORDER BY rowid",
                (signature,),
            ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]
