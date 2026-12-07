"""Failure-origin index with budgeted search (probe, SQLite FTS5)."""
from __future__ import annotations

import re
import sqlite3
import threading

_FTS_TOKEN = re.compile(r"[^\W_]\w*|\d+", re.UNICODE)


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
    """FTS5 failure index over ONE shared in-memory connection.

    A single :memory: connection with ``check_same_thread=False``, guarded by
    an RLock so every add/search/lookup on the shared connection is
    serialized. Rows written by one worker are visible to every other worker
    (the previous per-thread connections gave each thread its own empty
    database, so a cross-thread lookup returned nothing).
    """

    def __init__(self):
        self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._conn.execute("CREATE VIRTUAL TABLE failures USING fts5(signature, fix, owner, ref)")
        self._lock = threading.RLock()

    @property
    def db(self):
        return self._conn

    def add(self, signature: str, fix: str, owner: str, ref: str) -> None:
        with self._lock:
            self.db.execute("INSERT INTO failures(signature, fix, owner, ref) VALUES (?,?,?,?)", (signature, fix, owner, ref))
            self.db.commit()

    def search(self, query: str, budget: int = 3) -> list[dict]:
        q = fts5_phrase_query(query)
        if not q:
            return []
        with self._lock:
            rows = self.db.execute(
                "SELECT signature, fix, owner, ref FROM failures WHERE failures MATCH ? LIMIT ?",
                (q, budget),
            ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]

    def lookup(self, signature: str) -> list[dict]:
        with self._lock:
            rows = self.db.execute(
                "SELECT signature, fix, owner, ref FROM failures WHERE signature = ?", (signature,)
            ).fetchall()
        return [{"signature": r[0], "fix": r[1], "owner": r[2], "ref": r[3]} for r in rows]
