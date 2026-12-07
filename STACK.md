# Stack plan — Failure-as-Memory + Governed State (private, 2026-12-06)

**Design rule:** Nam Pyo Suh's lower-triangular cut (`FR = [A] DP`): lower primitives never import upper runtime layers. DP1–DP3 are pure stdlib; DP4–DP5 are thin host wiring. The rule is enforced by AST import tests, not by convention (`evidence/xngg-axiomatic.md`).

## Functional requirements → design parameters

| FR | DP1 RootLock | DP2 Origin+Tombstone | DP3 PureStub | DP4 CompactHook | DP5 ThinGlue |
|---|---|---|---|---|---|
| FR1 Atomic chain I/O | X | . | . | . | . |
| FR2 Origin + revocation | X | X | . | . | . |
| FR3 Stub formatting | X | . | X | . | . |
| FR4 Chunked fallback | X | . | X | X | . |
| FR5 Closed telemetry | X | X | X | X | X |

- **DP1–DP3 (pure-stdlib core):** zero `agent/*`, `tools/*`, `approval/*`, `hermes_cli/*`, `hermes_*` imports; plain dicts/strings across the line; standalone-testable in milliseconds; the exact production bytes run cold and under WASI.
- **DP4–DP5 (host wiring):** the `~62`-line seam (kvnloo's current series: `+94/-7` in 6 files) supplies hooks and host services; adapters stay thin.

## Components

### DP1 — RootLock / storage

- Append-only journal with a single root writer lock (`MEMORY.md.lock` pattern), `fsync + os.replace` atomic writes, directory fsync, and generation CAS. No cross-file lock-ordering deadlocks.
- Seed: `chain_core.py` `Host.lock` / `read_raw` / `anchor_path` / `doc_path` and `hermes_adapter._held_view` / `_doc_view` (anchor lock held across read + inventory; doc writes through the host's atomic path). See `TRACK-B-KVNLOO.md`. The DP1–DP3 probe imports it from the plugin's `memory-chain/` subdir and is part of the 18/18 suite (`proto/`, `verification/proto-tests.log`).
- Indexed retrieval: `SQLite WAL + FTS5` is the leading candidate (benchmark before committing); the `§`-delimited flat file remains the interchange format, not the query engine. Probe (`proto/bench_index.py`, 5,000 synthetic rows, 200 queries, limit 10): FTS5 p50 `0.036 ms` / p95 `0.0492 ms` vs flat substring p50 `0.3215 ms` / p95 `0.3468 ms` (~8× at p50). Synthetic in-memory evidence only — it informs, it does not decide (`verification/index-benchmark.json`).
- Content-addressed entries: `sha256` per entry/doc, `@doc:topic [sha256:12hex]` pointers so compaction stubs and readers can detect drift.
- Fail-closed writes: `MemoryStore(..., threat_scanner=UNSCANNED_NOOP)` is an explicit opt-in for tests/benches; an unregistered scanner returns a clear error on `_mutate` instead of silently persisting unscanned text (`7428983637` §II.A).

### DP2 — Origin + Tombstone

- Keyed state transitions with origin authority: user-only invariant plane (read-only to background review and autonomous turns), keyed mutable working-state plane, and append-only provenance.
- Tombstones are first-class records, not deleted text. A revoked fact cannot be re-inserted by `background_review.py` or a stale compaction summary (`#116788`).
- Seed: `chain_core.anchor_gate` refuses writes to unreferenced/orphaned docs — a proto-tombstone. Real tombstones and revocation are fresh-repo work (`TRACK-B-KVNLOO.md`).
- Failure-origin record: `guard/host/tool`, failure signature, fix, owner, provenance, timestamps, content hash. Cross-card wall ledger (`#115–#116`) links occurrences across sessions/cards. Fields stay separate: `verbatim`, `normalized`, `temporal_form`, `observed_at` (chain `002-lessons.md`, LAPSE) — never flatten the temporal form into the normalized fact.

### DP3 — PureStub / retrieval

- Budgeted reads: per-call char cap/pagination for chain docs; no whole-file loads into context.
- Compaction stubs name the doc and the exact re-read call (`memory(action="read", doc="<name>")`), with content-hash drift detection.
- Retrieval API returns plain dicts/strings: `search(query, budget)`, `read(name, cursor, budget)`, `lookup_failure(signature)`, `resolve(origin)`.
- Seed: `chain_core.read_doc` / `read_anchor` / `sanitize` / `transform_stub` / `orphans`. Indexed search, failure-origin records, and budgets are fresh-repo work (`TRACK-B-KVNLOO.md`).

### DP4 — CompactionHook / pre-action guard

- `pre_tool_call` enforcement: at failure time, look up prior occurrences before rerouting or escalating. Post-hoc reflection alone is explicitly rejected (`#41963`).
- Compaction hook writes provenance-bearing stubs; `on_compaction_stub` normalizes `target`/`action` so the taught call form actually triggers (`7428983637` §II.B.1).
- Telemetry denominator closed: plugin-handled reads and anchor-gate refusals are recorded before early returns (`7428983637` §II.B.4).
- Seed: `chain_core.transform_stub` + `veto`, `hermes_adapter.on_compaction_stub` / `on_pre_tool_call`, and the core-seam telemetry/host-service patches. The failure-time lookup is fresh-repo work (`TRACK-B-KVNLOO.md`). Probe: `proto/fams/guard.py` warns on a prior failure, blocks a tombstoned ref, survives a simulated summary re-insert, and links cross-card occurrences — part of the 18/18 suite (`verification/proto-tests.log`).

### DP5 — ThinGlue / adapters

- `adapters/hermes/`: hook bus + store veto seam; receives `host` (re-entry, scanner, feature gate, write-approval) and `store` (lock, raw read, parser, paths) from the seam. No private core imports.
- `adapters/cli/`: plain CLI entrypoint; `UNSCANNED_NOOP` only when explicitly requested.
- `adapters/mcp/`: MCP server exposing the same core.
- `adapters/wasi/`: the scorer/classifier module + `deploy.sh`; the seat declares kernel/arch, verifies module and kit hashes on itself, prints `SEAT_RECEIPT`. No file locking/subprocess under WASI — the read path and classifier only.
- `adapters/ci/`: cold-checkout runner and fleet matrix.
- `adapters/github-action/`: `.github/workflows/backlog-watch.yml` + `bot/backlog_watch.py` — scheduled ETag polling of the upstream event stream, rig verification on change, kernel receipts, and a private GitHub issue as the human gate. Upstream is read-only; no comments, labels, closes, or assignments are written to `NousResearch/hermes-agent`. Each digest carries a verification card: 40/8 composition (40/40 fired) + kernel CEG/decision verdicts + instrument receipts.
- Seed: `hermes_adapter.py` + `plugin.yaml` + `core-seam/against-main-plus-memv3-fix/`. CLI/MCP/WASI/CI adapters are fresh-repo work (`TRACK-B-KVNLOO.md`). Probe: `proto/fams/host.py` writes docs through an `atomic_write_text` callback with no host runtime import; threats block, no scanner fails closed, `allow_unscanned` is explicit — part of the 18/18 suite (`verification/proto-tests.log`).

## Proposed repo layout

```
failure-as-memory/            # working name; maintainer's call
  core/                       # DP1-DP3, pure stdlib
    storage.py  authority.py  retrieval.py  stubs.py  schema.py
  adapters/
    hermes/  cli/  mcp/  wasi/  ci/
  schema/                     # SQLite migrations + JSON schemas
  tests/                      # unit, contract, cold, cross-runtime, adversarial
  bench/                      # fleet matrix, WASI, replay, pre-registration
  receipts/                   # kernel lineage/CEG/decisions, seat receipts
  docs/                       # design, provenance, can't-do list, credits
  README.md  LICENSE  pyproject.toml
```

## Interfaces (the line between core and host)

- `Host` callbacks (from `chain_core.py`): `anchor_path`, `lock`, `read_raw`, `parse_entries`, `scan`, `feature_enabled`, `write_approval_on`, `core_read`, `write_doc`. New: `atomic_write_text`, `scan_for_threats`, `first_threat_message`, `host_feature_enabled` (per `8a34765c`).
- Hook names: `memory_tool_call`, `transform_memory_schema`, `transform_memory_block`, `transform_compaction_stub`, `pre_tool_call` (`memory_store_write`, `memory_prompt_read`).
- Call normalization: `effective_target = target or "memory"`; `effective_action = action or ("read" if doc and not operations else None)` in both callbacks (`7428983637` §II.B.1).
- Anchor inventory: hold the anchor lock across read + inventory scan; extract referenced doc names from raw anchor entries while keeping `resp["entries"]` masked (`7428983637` §II.B.2).

## Data model (proposed; validate before build)

- `failures(id, signature, fix, owner, origin, verbatim, normalized, temporal_form, observed_at, content_hash)`
- `occurrences(id, failure_id, session_id, card_id, cycle, evidence_ref, created_at)`
- `fixes(id, failure_id, description, commit_ref, verified_by, verified_at)`
- `tombstones(id, target_ref, reason, origin, created_at, revoked_by)` — append-only; resurrection attempts are logged.
- `derived_artifacts(id, source_ref, kind, content_ref, revoked_at)` — summaries, embeddings, profiles; swept when the source is tombstoned (chain `002-lessons.md`).
- `provenance(entity, activity, edge, digest, verification_status, topology_status)` — mirrors the kernel lineage contract (`valid_dag`, `fully_verified`).
- `docs(name, generation, sha256, char_count, updated_at)` and `chunks(doc_id, ordinal, text, embedding_ref)` for budgeted retrieval.

## Lifecycle and cost account

The eight operators (write, offload, recall, retrieve-inject, materialize, evict, consolidate, forget) and their costs are mapped in `LIFECYCLE.md`. DP1 owns write/offload/materialize; DP2 owns evict/forget and authority; DP3 owns recall/retrieve-inject; DP4 owns the pre-action gate and compaction stubs; DP5 owns transport. One ledger, not one per layer.

## Verification stack (the part that makes it real)

- **Pre-registration:** expected receipts committed before runs (`PRE-REGISTRATION.json` pattern); divergence is a finding, never an edited expectation.
- **Cold checkout:** fresh sparse checkout at the exact head; no repo layout or history; host services stubbed at the seam; the same tests run.
- **Adversarial arm:** the stale mutant must return `FINDING` (`stale_reads: 50`, `phantom_reads: 0`, exit 1). If it returns ALL PASS, the instrument is broken — HARNESS-FAULT.
- **Cross-runtime:** CPython, WasmEdge, wasm3, Node built-in WASI; same module bytes; case table `7/7`; `126`-row transcript agreement `1.0`; `RUNTIME-INVARIANT`.
- **Fleet matrix:** 9 seats (8 plus the rig); per-seat `kit_sha256` + `SEAT_RECEIPT`; gaps named (github-windows, avrea-windows, WSL `wasirun-node`), never pooled.
- **Independent review:** blind label pass, independent judge (`90%` agreement or UNSCORED), 3-lane red-team rotation; round-2 re-score on receipts.
- **Kernel:** lineage receipts (`valid_dag`/`fully_verified`), CEG valid, decision ledger valid with negative results; the kernel is the carriage, not the evidence.
- **40/8:** all 40 mechanisms fire with observable evidence; MIS-FIRES self-accounted; the loop stops at its knee.

## Deployment and rollback

- `bash kit/deploy.sh user@host`: seat declares kernel/arch → runtime provisioned → module + kit copied → hashes verified on the seat → instrument + battery run → `SEAT_RECEIPT` printed.
- Writes only to the user's home (`~/wasm`, optional `~/.wasmedge`); no sudo, no services, no cron; removal is deleting the copied directory.
- Two-way doors everywhere: additive repos, staged answers, reversible adapters. Public surfaces move only on the maintainer's word.

## Security and provenance

- Threat scanning is a host callback; core never imports the scanner. Fail-closed by default; `UNSCANNED_NOOP` is explicit.
- No secrets in receipts; private repo names never appear in public comments.
- Credits: Finn763 (`#116673` chain-doc design), jfugalde (read hardening), kvnloo (boundary semantics, `/pin`, seam, plugin), 3oltan-seo (field contour), the cold-rerun reviewer (cold reruns), xngg1021 (architectural cuts, kernel, public-domain input).