# Lifecycle + cost account — Failure-as-Memory + Governed State (private, 2026-12-06)

**Source:** memory-chain `002-lessons.md` (life-cycle survey, delivery-not-storage, selective-forgetting caveats, fold economics). This is the accounting frame for the stack; it is not a claim that the operators are implemented.

## States

- **Compute-active:** in the current context window and participating in inference.
- **Compute-inactive:** outside the window but recoverable — on disk, in the journal, in a tombstone, in a derived artifact.
- State is a property of the memory, not a location. The same record can move between states; the cost account follows it.

## Operators and their stack mapping

| Operator | Stack mapping | Cost account | Receipt |
|---|---|---|---|
| write | DP1 journal append + DP2 origin/tombstone | bytes written, fsync cost, scan cost | `proto/fams/host.py`, `verification/proto-tests.log` |
| offload | DP1 append-only journal / sidecar | storage bytes, index maintenance | `proto/fams/retrieval.py` |
| recall | DP3 budgeted search / lookup | query latency (FTS5 p50/p95), tokens returned | `verification/index-benchmark.json` |
| retrieve-inject | DP3 read with cursor + budget; DP4 stub re-read | tokens injected, cache-shape impact | `proto/fams/retrieval.py` |
| materialize | DP1–DP3 cold checkout / WASI module | build time, module bytes, seat setup | `verification/wasi-wasmedge.log`, `verification/wasi-node.log` |
| evict | DP2 tombstone + derived sweep | bytes removed from active set, sweep coverage | `proto/fams/authority.py`, `proto/fams/derived.py` |
| consolidate | DP1–DP3 fold: briefs + retrievable originals; never summary-of-summary without provenance | model calls (must be zero for deterministic folds), drift risk | `LIFECYCLE.md` invariants |
| forget | DP2 revocation + derived sweep + archive-before-delete | lineage retained, resurrection attempts logged | `proto/fams/authority.py`, `verification/proto-tests.log` |

## Invariants

- **Provenance closure:** no summary without its predecessors.
- **Task-safety:** never evict the preconditions of an active goal.
- **User content is inviolable:** no silent mutation of user-authored entries.
- **Archive before delete:** the tombstone leaves the trace; repair writes a version, never a deletion.
- **Forget only after banking:** the evidence is durable before the active copy is pruned.
- **No hidden maintenance cost:** background consolidation, indexing, and revalidation are priced in the same account as foreground reads.

## Metrics

- Bytes stored / bytes active / bytes evicted.
- Tokens injected per retrieval; retrieval p50/p95; cache-shape stability.
- Derived-artifact sweep coverage (summaries, embeddings, profiles).
- Revalidation cost per repaired record; resurrection attempts blocked.
- Background maintenance time and model calls (target: zero for deterministic folds).

## Relationship to the stack

DP1 owns write/offload/materialize; DP2 owns evict/forget and authority; DP3 owns recall/retrieve-inject; DP4 owns the pre-action gate and compaction stubs; DP5 owns transport. The account is one ledger, not one per layer.