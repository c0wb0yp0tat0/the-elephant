# Probe: DP1–DP3 core on kvnloo's chain_core (throwaway)

This is a probe, not the product. It tests whether the fresh repo can take
`kvnloo/hermes-memory-chain`'s `chain_core.py` as a dependency (rather than a
fork) and add the substrate the plugin deliberately lacks:

- append-only tombstones with origin authority,
- a failure-origin index with budgeted search (SQLite FTS5),
- budgeted doc reads with content-hash drift detection,
- compaction stubs with a re-read call.

## Result (2026-12-06)

`python3 -m pytest proto -q` → **18 passed** (`verification/proto-tests.log`).

Integration finding: `chain_core.py` lives in the plugin's `memory-chain/`
subdirectory, not the repo root. The dependency path is
`/root/workspace/repos/hermes-memory-chain/memory-chain`; the first probe run
failed on that path and the rerun passed. That is the kind of detail the probe
exists to surface.

The probe also covers the pre-action guard (prior failure warns, tombstoned ref
blocks, revocation survives a simulated summary re-insert, cross-card
occurrences share one failure), the atomic-write callback (doc writes use the
host callback, threats block, no scanner fails closed, `allow_unscanned` is
explicit), derived-artifact revocation (summary/embedding/profile sweep),
concurrency guards (stale generation, phantom tool, append reorder), and
differential/metamorphic/round-trip admission against a trusted flat scan.

The probe does not claim the Python core runs under WASI. The WASI claim is
for the classifier/decision-rule module; this probe tests the core cold.

## Indexed-store probe (2026-12-06)

`python3 proto/bench_index.py` → `verification/index-benchmark.json`.
5,000 synthetic rows, 200 queries, limit 10: FTS5 p50 `0.036 ms` / p95
`0.0492 ms`; flat substring p50 `0.3215 ms` / p95 `0.3468 ms`. FTS5 is ~8×
faster at p50 in this synthetic in-memory probe. It informs, it does not decide,
the indexed-store choice.

## Run

`KVNLOO_PLUGIN=/path/to/hermes-memory-chain/memory-chain python3 -m pytest proto -q`
(default path: `/root/workspace/repos/hermes-memory-chain/memory-chain`).