# Strategy — Failure-as-Memory + Governed State (private, 2026-12-06)

**One line:** close the RFC small, harden the plugin route, and build the harness-neutral substrate that makes failure memory enforceable and revocation durable — then let the comment write itself from the receipts.

**Status:** strategy, not a comment draft. The public answer (`ANSWER.md`) is downstream of this plan and stays word-gated. The 2026-12-05 assembled reply (`7441120986`) is a separate, already-posted artifact.

## The problem, stated as engineering

- Built-in `MEMORY.md` is a `2,200–3,750`-char flat system-prompt buffer with observer-only post-compaction hooks and no multi-provider composition (xngg1021, `7421343736` §2). It cannot carry cross-card failure-origin ledgers, failure-time reflection, origin-authority planes, or revocation tombstones.
- Failure records are written but not read: kvnloo measured a `6.4%` failure-log lookup rate and `~41.5%` silent move-on rate. `#41963` was withdrawn for the same reason: post-hoc reflection without a pre-action blocking mechanism is necessary but not sufficient (`7421343736` §4).
- Flat text has no primary keys, no generation CAS, and no structural write-authority split. `background_review.py` (`#116788`) and stale compaction summaries can re-insert deleted facts. Regex scanning cannot stop trust laundering through summaries and echoes (`7421343736` §6).
- The upstream queue cannot absorb the heavy layers: `3,483` `tool/memory` PRs, `546` merged (`15.7%`), `797` open, `2,140` closed unmerged; `plugin-catalog` closed PRs merged at `~73.8%`. Core grew from `~15K` to `1.66M+` lines on a `~151`-day doubling slope (`7421343736` §1, `7428983637` §I.3). The answer is a smaller core ask and a separate home for the substrate.

## The strategic choice: dual-track delivery, then a fresh repo

### Track A — the safety floor stays in core (small, surgical)

- `#141876`: restore `read` plus the two `_sanitize_entry` chokepoints; fold the `#121` echo-leak fixes into it. Current state: open, `P2`, `0` review comments, updated `2026-12-05`.
- `#118` minimal seam: memory hook bus + store-level write veto. kvnloo's current seam is `+94/-7` across 6 files (5 patches per series) with `host` services injected; `xngg/store-zero-host-imports` (`8a34765c`) makes the store stdlib-only at import.
- Lean `@doc:` chain only if it wins the arena replay; score the 46-session compaction replay on **next-turn re-read/action recovery**, not summary overlap (`7421343736` §3).
- Exit: `#141876` + seam merged or pinned locally; E8 battery `0/8` leaks; `82` head tests pass; pin framework `34/34`.

### Track B — the plugin route is the bridge, not the destination

- `kvnloo/hermes-memory-chain` (MIT), `port/v0.1`: already split into `memory-chain/chain_core.py` (pure stdlib, zero `tools.*`/`approval.*`/`hermes_*` imports) and `memory-chain/hermes_adapter.py` (thin wrapper, no private core imports). `hermes plugins validate`: `ok: true`, `0` warnings.
- **Fold decision:** pin `5422589029` as the reference adapter; do not build a parallel plugin. The DP-by-DP mapping and the remaining gaps are in `TRACK-B-KVNLOO.md`.
- Verified on this host at `f7373501` + `floor-141876` + `against-main-plus-memv3-fix`: **47/47 tests pass** (`verification/plugin-tests.log`).
- Remaining plugin work: activate CI (`ci/ci.yml` → `.github/workflows/`), test `hermes plugins install`, extract the atomic-write callback so doc writes no longer need the host store engine, and keep the core/adapter split enforced by `test_core_is_harness_neutral.py`.
- Install findings: the install path works and enables by name, but the repo-root `plugin.yaml` warning and the doctor id-lookup miss are packaging rows for kvnloo's repo. Doctor passes by path when the seam is on `PYTHONPATH` (`TRACK-B-KVNLOO.md`).
- Role: reference adapter and migration path. The heavier failure-origin/provenance substrate does not live here.

### Track C — the fresh repo: Failure-as-Memory + Governed State

- New, harness-neutral home with its own issue tracker and storage schema from day one, unencumbered by `MEMORY.md` char caps (`7421343736` §3).
- Contents: kvnloo's failure-origin / cross-card wall ledger (`#115–#116`), failure-time reflection channel, origin-authority planes, enforced tombstones, indexed retrieval, and pre-action guards.
- Connects back to Hermes through a thin catalog plugin and the `#118` seam. The same core runs as a plain CLI, CI runner, MCP server, or WASI module without rewriting storage logic.
- Working name: `failure-as-memory` (placeholder; maintainer's call). License: MIT proposed; xngg1021's thread contributions are public-domain/open community input with zero proprietary claim (`7428983637` §III).

### Track D — the field and the bench are the acceptance test

- `3oltan-seo`'s contour: cold-detail resolution `≥90%` falsifier, miss-rate trend per bucket, `4×–8×` whole-run windows, `≥0pp` at `300+` cycles.
- Fleet: seat-rig, uConsole R-01 (riscv64), PocketCHIP (armv7l), avrea ×4, github-ubuntu, github-windows, WSL2 (`seat-win-wsl2`). The fleet battery's run table holds 8 rows: 7 PASS, 1 red before-kit on avrea-windows (Python `3.15.2` provisioning); the run's own conclusion was failure and the red row stays named, never pooled into a green (`verification/fleet-battery-20261203.md`).
- WASI bench: **9 seats — 8 plus the rig.** Historical 8-seat matrix: `7/8` kitted, `6/8` scorer PASS; the rig's own check on this host: `wasi-ok` + case table `7/7` under WasmEdge and Node (`verification/wasi-wasmedge.log`, `verification/wasi-node.log`). Native Windows host `seat-win-wsl2` (WSL2 seat-win-wsl2), run `47618115020`: **KITTED**, 400 files, read-restore `9ae32fde…` ALL PASS, attack battery **14/14 ALL CASES CAUGHT**, `SEAT_RECEIPT 9bf2a76c…`; its `wasirun-node` WASI row is the named Windows-stratum gap (`verification/native-windows/`). github-windows no-verdict, avrea-windows not run (Python `3.15.2` provisioning). Gaps are named, never pooled into a green.
- `46`-session compaction replay: kvnloo's frozen field set is **46 sessions / 59 summaries** (originals kept). Public baseline (`7395634609`, `7427653761`): next-turn re-read **33/52 (63%)** vs a `10%` null control; within three turns **51/59 (86%)** vs `12%`; summary-named items re-read `2.6–4.6×` more often. The `@doc:` stub arm has not been run. Score next-turn re-read/action recovery, not summary overlap. Corpus is kvnloo's, not staged locally.
- **Bot machinery:** a scheduled GitHub Actions watchdog in this private repo polls the upstream event stream with ETag/`If-None-Match` (304s are free), fetches details only for items that moved, runs the rig's instruments on change, records kernel CEG/decision receipts, and updates a private issue assigned to the maintainer. Each digest carries a verification card: 40/8 composition + kernel verdicts + instrument receipts. Upstream is read-only. The full seat battery is dispatchable on human approval (`bot/README.md`). The first CI run exposed search-scope churn and a `/root` permission bug; both are fixed. State lives in `actions/cache`; two consecutive CI runs (`47624039879`, `47624092407`) completed with no commits and no issue noise.

## What we are not doing

- Not expanding `#143379` into an umbrella, and not packing failure-origin/provenance into `MEMORY.md`.
- Not shipping a fixed `K=10` recency gate: the full envelope is a measured `FAIL` (`f4b47c10…`, `13,200` rows; `verification/k-recency-gate.log`).
- Not doing post-hoc-only reflection, voluntary-read-only enforcement, or upstream-merge-odds scoring (kvnloo: it did not beat chance).
- Not drafting the public comment first. The comment is a readout of the receipts.

## Success criteria (measured, not asserted)

| Dimension | Criterion | Instrument |
|---|---|---|
| Safety floor | `0/8` leak cells; splice cells `0`; `82` head tests pass; pin `34/34` | E8 battery, head suite, pin reverify |
| Read restore | `9e45b168…` ALL PASS; `4fa0d60a…` UNCHANGED; `3ff6aee4…` GREEN-GREEN-GREEN-RED | plain/WASI kits |
| Field | cold-detail `≥90%`; miss-rate trend per bucket; `≥0pp` at `300+` cycles, `4×–8×` | contour instrument |
| Replay | next-turn re-read/action recovery improves on the `46`-session corpus | replay harness + independent judge |
| Enforcement | failure-origin lookup rate `>6.4%` baseline; silent move-on `<41.5%`; revocation resurrection `0` | pre-action guard + ledger |
| Retrieval | bounded char/token budget; no whole-file loads; indexed query p95 recorded | FTS5/index benchmark |
| Portability | same module bytes; case table `7/7` under WasmEdge, wasm3, Node WASI; `126`-row transcript agreement `1.0` | WASI xcheck + fleet matrix |
| DP1–DP3 probe | `18/18` tests; `chain_core` imported as a dependency from `memory-chain/`; tombstones, FTS5 failure index, budgeted reads, stubs, pre-action guard, atomic-write callback, derived sweep, concurrency guards, metamorphic admission | `proto/`, `verification/proto-tests.log` |
| Governance | lineage `valid_dag`/`fully_verified`; CEG valid; decision ledger valid incl. negative results; `40/40` mechanisms with observable evidence | kernel + run record |

## Phasing and exit criteria

1. **Phase 0 — close the RFC small.** `#141876` + `#121` + seam merged or pinned; E8 `0/8`; `82` tests; pin `34/34`. Exit: core ask is frozen.
2. **Phase 1 — harden the plugin route.** CI active, install path tested, atomic-write callback extracted, core/adapter import test green, `3oltan-seo` trial on his contour. Exit: plugin is a reference adapter, not a fork of core logic.
3. **Phase 2 — stand up the new repo skeleton.** DP1–DP3 pure-stdlib core, schema, adapters (Hermes/CLI/MCP/WASI), can't-do list, cold tests, kernel lineage/CEG/decision ledgers. Exit: same bytes run cold and under WASI with identical receipts.
4. **Phase 3 — failure-origin + pre-action enforcement.** Failure-origin record schema, failure-time lookup, origin-authority planes, tombstones, revocation. Exit: lookup/move-on/resurrection metrics move against the baselines.
5. **Phase 4 — field and bench.** `3oltan-seo` contour, fleet matrix, `46`-session replay, independent red-team, ACES loop to the knee. Exit: every success criterion has a receipt.
6. **Phase 5 — the comment.** Written from the receipts, staged, word-gated.

## Owners (proposed, not assumed)

- Operator: scope, word gate, public surfaces.
- kvnloo: plugin/seam, failure-origin ledger, core cuts.
- 3oltan-seo: field contour and falsifiers.
- the cold-rerun reviewer: cold reruns and independent reads.
- Finn763: chain-doc design and provenance.
- jfugalde: read hardening and patch measurement.
- xngg1021: review, ingredients, kernel; public-domain input.
- This repo: strategy, stack plan, receipts, and the run record.

## Open rows (UNKNOWN, not invented)

- Final repo name, license, and governance.
- Indexed store choice (`SQLite WAL + FTS5` is the leading candidate; benchmark before committing).
- `46`-session replay corpus availability and scrubbing; `hermes-compression-eval` ships 3 tracked fixtures. The untracked high-density fixture contains a maintainer-handle PII hit and is excluded until scrubbed.
- `hermes plugins install` path and CI activation.
- Atomic-write callback extraction from the host store engine.
- Windows WASI runtime path (github-windows, WSL `wasirun-node`) and avrea-windows Python `3.15.2` provisioning.
- Upstream merge timing for `#141876` and the seam.