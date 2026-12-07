"""Probe: SQLite FTS5 vs flat substring scan for failure-origin lookup."""
from __future__ import annotations

import json
import random
import sqlite3
import statistics
import time
from pathlib import Path

N = 5000
QUERIES = 200
random.seed(7)
verbs = ["parser", "memory", "gateway", "session", "compaction", "tombstone", "anchor", "plugin", "read", "write"]
rows = [
    {
        "signature": f"{random.choice(verbs)} failure {i} code {random.randint(100, 999)}",
        "fix": f"guard {i}",
        "owner": "probe",
        "ref": f"s{i}",
    }
    for i in range(N)
]
terms = [random.choice(verbs) for _ in range(QUERIES)]


def timed(fn):
    start = time.perf_counter()
    out = fn()
    return (time.perf_counter() - start) * 1000.0, out


db = sqlite3.connect(":memory:")
db.execute("CREATE VIRTUAL TABLE failures USING fts5(signature, fix, owner, ref)")
db.executemany("INSERT INTO failures(signature, fix, owner, ref) VALUES (:signature,:fix,:owner,:ref)", rows)
db.commit()

fts_times = []
flat_times = []
for term in terms:
    t, _ = timed(lambda: db.execute("SELECT ref FROM failures WHERE failures MATCH ? LIMIT 10", (term,)).fetchall())
    fts_times.append(t)
    t, _ = timed(lambda: [r["ref"] for r in rows if term in r["signature"]][:10])
    flat_times.append(t)


def summary(values):
    values = sorted(values)
    return {
        "p50_ms": round(statistics.median(values), 4),
        "p95_ms": round(values[int(len(values) * 0.95) - 1], 4),
        "mean_ms": round(statistics.mean(values), 4),
    }


result = {
    "probe": "sqlite-fts5-vs-flat-substring",
    "rows": N,
    "queries": QUERIES,
    "limit": 10,
    "fts5": summary(fts_times),
    "flat": summary(flat_times),
    "note": "Synthetic in-memory probe; informs, does not decide, the indexed-store choice.",
}
print(json.dumps(result, indent=2))
Path(__file__).resolve().parents[1].joinpath("verification/index-benchmark.json").write_text(json.dumps(result, indent=2) + "\n")
