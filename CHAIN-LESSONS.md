# Chain lessons applied (private, 2026-12-06)

**Source:** memory-chain `INDEX.md` + `001-conventions.md`, `002-lessons.md`, `003-preferences.md`, `004-network.md`, `012-rfc-cluster.md`, `021-HANDOFF-20261125.md`, `022-HANDOFF-20261129.md` (read 2026-12-06). The chain is the durable home; this file maps the lessons that change the strategy and stack. It does not replace them.

## The lessons that change the build

| Lesson (chain) | Where it lands here | Receipt |
|---|---|---|
| **A remembered failure that cannot stop an action is not a safeguard. It is a note.** (002, PROJECTMEM / WalrusSession-7) | DP4 pre-action guard: failure-time lookup before the action; post-hoc-only reflection is refused | `proto/fams/guard.py`, `verification/proto-tests.log` |
| **Revocation must sweep derived artifacts** — raw → summary → embedding → profile; deleting the source is insufficient; the provenance field locates the injection points; re-dream eligibility is the counterfactual splice (002, AUBench / execution-state unlearning) | DP2 tombstones + `DerivedRegistry.sweep(source_ref)` marks summaries, embeddings, and profiles revoked; reads still return rows with the revoked flag | `proto/fams/derived.py`, `verification/proto-tests.log` |
| **The eight lifecycle operators belong in one budgeted cost account** — write, offload, recall, retrieve-inject, materialize, evict, consolidate, forget (002, life-cycle survey) | `LIFECYCLE.md`: states, operators, costs, and invariants; background maintenance is not a hidden cost | `LIFECYCLE.md` |
| **Oracle-free admission = differential + metamorphic + round-trip** (002, operator induction) | `proto/test_proto.py`: FTS5 vs a trusted flat scan, reversed insertion order, and round-trip agreement; a new operator is exercised against a trusted one, not alone | `verification/proto-tests.log` |
| **Concurrency anomalies name the untested gap** — stale-generation, phantom-tool, causal-cascade, tool-effect reordering; append-only + commutative reducers, version-vector/CAS, compensate-don't-retry (002) | DP1 generation CAS + `proto/fams/concurrency.py`: stale-generation, phantom-tool, and append-reorder probes | `verification/proto-tests.log` |
| **Delivery, not storage** — the reliable memory channel is the one the agent never has to think about; harness-owned store injection (002, delivery-not-storage) | DP1/DP3: harness-owned journal + budgeted retrieval; compaction stubs point to the exact re-read call | `proto/fams/retrieval.py`, `verification/proto-tests.log` |
| **The fold, not the squeeze** — fold downstream instead of compressing; originals stay retrievable; user content is inviolable (002) | DP1 append-only journal + DP3 stubs; `LIFECYCLE.md` keeps the fold and the store as separate jobs | `LIFECYCLE.md` |
| **Selective forgetting is caveated** — forget only after the evidence is banked, provenance-closed, task-safe, reversible, and auditable (002) | DP2 tombstones + derived sweep; eviction policy in `LIFECYCLE.md`; no silent deletion | `LIFECYCLE.md`, `proto/fams/authority.py` |
| **Trust is provenance-derived, not content-inferred** — human > agent > auto, closed enum at write; the subject can never self-certify (002, trust ladder) | DP2 origin authority + user-only invariant plane; `origin` is a required field on tombstones and failure records | `proto/fams/authority.py`, `STACK.md` |
| **Revocation leaves a body** — correction + revocation are one write; the tombstone returns for the query that would have surfaced the mistake (002, vectr) | DP2 tombstones are first-class records, not deleted text; reads still return the row with its revoked flag | `proto/fams/authority.py`, `verification/proto-tests.log` |
| **Temporal-form evidence must not be flattened** — keep original wording, normalized fact, temporal form, and observation time in separate fields (002, LAPSE) | Failure-origin record schema gains `verbatim`, `normalized`, `temporal_form`, `observed_at` | `STACK.md` |
| **A scope that is not enforced at runtime is a document** (004, SCOPE-MCP) | DP4 pre-action guard + fail-closed writes; the can't-do list is enforced by tests, not prose | `proto/fams/guard.py`, `verification/proto-tests.log` |
| **The anti-bottleneck doctrine** — down-protocol, storm-in-the-protocol, offload-to-lean, two-way doors (002) | Tracks A–D are reversible; adapters are swappable; the private repo is ungated; public surfaces move only on the word | `STRATEGY.md` |
| **The night-shift failure class** — the head does adjudication, gates, and the report; mechanical work goes to lanes with artifacts and notify+wake (002) | Probe work is delegated to lanes with artifact contracts; the head verifies and folds | this run's delegation + receipts |
| **The write-guard** — under pressure, refuse the repeated tail; end on facts + the next move, once (002, repetition signature) | Replies end on the state and the next probe; no repeated sign-offs | this document |
| **The credit doctrine** — cite prior art and credit everyone involved; the work builds up the people (002) | `TRACK-B-KVNLOO.md`, `STACK.md` credits, `evidence/` | `TRACK-B-KVNLOO.md` |
| **The scroll-up is the substrate** — the record before the question; re-read the chain instead of asking the user to repeat (004) | This file exists because the chain was re-read; the ask-again loop is refused | this document |
| **The private repo is ungated** — the creative space; the public surface is the gate (004) | This repo is private and ungated; public surfaces move only on the word | `README.md` |

## What is not adopted

- No mechanism is adopted at face value. The chain is prior art and doctrine; the stack adapts it to this substrate and this rig.
- No new public posting follows from this file. The comment remains downstream.