# Rig evidence — what is real, what it proves, what it does not (private, 2026-12-06)

**Rule:** every claim in `STRATEGY.md` and `STACK.md` traces to a row here. Receipts are files in `verification/` or named historical records. A green job is not a receipt; the digest is.

## Instruments run on this host (2026-12-06)

| Instrument | Command | Result | Receipt / log |
|---|---|---|---|
| Read-restore envelope | `sh RUN.sh` (plain kit) | GREEN-GREEN-GREEN-RED CONFIRMED | `3ff6aee45b16d45b…` · `verification/read-restore-envelope.log` |
| Read-restore 4-arm, 320 cycles, store `6609dac` | `HERMES_REPO=… sh run-read-restore.sh` | `9e45b168282a9b97…` ALL PASS; `4fa0d60ad81ef84e…` UNCHANGED; `14,480` bits | `verification/read-restore-instrument.log` |
| K-recency full envelope | `sh RUN.sh` (staged gate kit) | `f4b47c106a75d534…` RECEIPT MATCH: CONFIRMED; verdict **FAIL** | `verification/k-recency-gate.log` |
| WASI positive control | `wasmedge hello.wasm`, `node node-wasi-runner.mjs hello.wasm` | `wasi-ok` both | `verification/wasi-hello.log` |
| WASI case table | `python3 xcheck.py --cases` (WasmEdge), `--runtime ./wasirun-node` | `7/7`, `0` failures, CASE-TABLE-PASS both | `verification/wasi-wasmedge.log`, `verification/wasi-node.log` |
| Plugin route | `f7373501` + `floor-141876` + `against-main-plus-memv3-fix`, `pytest tests -q` | **47 passed** (`5422589029`) | `verification/plugin-tests.log` |
| Plugin validation | `hermes plugins validate memory-chain --json` | `ok: true`, `warnings: []` | `verification/plugin-validate.json` |
| Plugin install + enable | `hermes plugins install kvnloo/hermes-memory-chain --ref 54225890294f… --yes-deps` then `plugins enable memory-chain` | install + enable **work**; repo-root `plugin.yaml` warning; `doctor memory-chain` id lookup misses; doctor by path with the seam on `PYTHONPATH` **passes** (5 hooks) | `verification/plugin-install.log`, `verification/plugin-install-enable.log`, `verification/plugin-doctor-patched.log` |
| E8 safety floor | `leak-battery.py` at `57fcfc22` + E8 patch | **0/8 leaks** (all cells `leak=False`); envelope literal is leak-expecting, so it prints UNEXPECTED on the fixed state | `verification/e8-battery-receipts.json` |
| E8 head tests | `pytest tests/tools/test_memory_tool.py -q` | **82 passed** | same work block |
| Pin framework | `1d3048d82d`, 4 suites | **34/34** (12 acceptance + 5 frame + 2 cross-session + 15 matrix) | `verification/pin-34-reverify.json` |
| Kernel | `academic-research-kernel doctor` | `ok`; `24` MCP tools; `26` schemas; core verification ready | `verification/kernel-doctor.json` |
| Kernel test suite | `uv run --extra research --with pytest python -m pytest tests -q` | **352 passed** | `verification/kernel-tests.log` |
| Compression-eval tracked suite | `pytest tests -q` with untracked fixtures set aside | **33 passed**; untracked `fixture-high-density-real.json` has a PII hit and is excluded until scrubbed | `verification/compression-eval-tests.log` |
| Mechanism validators | `validate_run.py runs/whole-lab-verify-20261204` | **PASS**; repo-wide `validate_repository.py` flags `background-review-72269-20261205` missing worker files (local run state) | `verification/mechanism-whole-lab-validate.log`, `verification/mechanism-validate-repository.log` |
| DP1–DP3 probe | `python3 -m pytest proto -q` | **18 passed**; `chain_core` imported as a dependency from `memory-chain/`; tombstones, FTS5 failure index, budgeted reads, stubs, pre-action guard, atomic-write callback, derived-artifact sweep, concurrency guards, metamorphic admission | `verification/proto-tests.log` |
| Indexed-store probe | `python3 proto/bench_index.py` (5,000 rows, 200 queries) | FTS5 p50 `0.036 ms` / p95 `0.0492 ms` vs flat p50 `0.3215 ms` / p95 `0.3468 ms` (~8× at p50); synthetic, informs not decides | `verification/index-benchmark.json` |

Patched store identity: `34973b36eb09200f836dca58d4909dd50dd6b533a37b3377cdec1926d69a7461` (`57fcfc22` + E8), matching the canonical E8 receipt (`verification/e8-fix-receipts-canonical.json`).

## Historical records carried (not re-run today)

| Record | What it shows | Where |
|---|---|---|
| Fleet battery `47182381640` (2026-12-03) | 7 seats ALL PASS with matching instrument/roundtrip/read-api receipts; avrea-windows red pre-kit on Python `3.15.2` | `verification/fleet-battery-20261203.md` |
| WASI bench `47522831924` + WSL re-measure `47525137721` (2026-12-05) | 8-seat matrix: `7/8` kitted, `6/8` scorer PASS; github-windows no-verdict; avrea-windows not run; WSL KITTED with the Windows-stratum WASI gap. Planning count (maintainer, 2026-12-06): **9 seats — 8 plus the rig**; the rig's own check is `wasi-ok` + case table `7/7` under WasmEdge and Node. | `verification/wasi-bench-20261205.md` |
| Native Windows host `seat-win-wsl2` (WSL2 seat-win-wsl2), run `47618115020` (2026-12-06) | **KITTED**, 400 files; read-restore `9ae32fde…` ALL PASS; attack battery **14/14 ALL CASES CAUGHT**; escalation/enforcement expected; WASI `wasirun-node` CASE-TABLE-FAIL — the named Windows-stratum gap, not hidden. `kit_sha256 2fd6a9cd…`; `SEAT_RECEIPT 9bf2a76c…` | `verification/native-windows/` |
| Backlog watchdog (this repo) | Baseline: **59 items**, `0` changes; ETag `304` silence in **2.3s**; forced event replay **1 change**, then silent on repeat. CI runs `47624039879` + `47624092407`: **success, no commits, no issue comments** — idle ticks are silent and state lives in `actions/cache`. Private issue `#1` assigned to the maintainer; upstream read-only. Verification card: **40/40 fired**, CEG valid, decisions valid, digest `d48e6aabcde8…`. | `bot/`, `bot/outbox/latest.md`, `bot/receipts/` |
| `whole-lab-verify-20261204` | E8 `0/8`, `82` tests, B1 cross-implementation `78f097a2…`, 3-lane blind red team, kernel lineage/CEG/decision receipts, tool-layer proof | `the mechanism catalog/runs/whole-lab-verify-20261204/` |
| `the mechanism catalog` ACES record | C1–C43: local-model memory-chain viability, per-class thresholds, adversarial confabulation stress, honest re-verification | `the mechanism catalog/docs/mission-flow/LIVING-HOME-REPO-BRIDGE/SMALL-MODEL-MEMORY-ACES.md` |
| `portable-instrument-kit` EVIDENCE | 9 machines, 3 runtimes, `27` seat-runs, zero failures | `portable-instrument-kit/EVIDENCE.md` |
| `kvnloo/hermes-memory-chain` `port/v0.1` @ `5422589029` | Pure-stdlib `chain_core.py` + thin `hermes_adapter.py`; core-seam patch series; the reference adapter folded into Track B | `TRACK-B-KVNLOO.md` |
| kvnloo replay set (`7395634609`, `7427653761`) | **46 sessions / 59 summaries**, originals kept; next-turn re-read **33/52 (63%)** vs `10%` null; within 3 turns **51/59 (86%)** vs `12%`; summary-named items re-read `2.6–4.6×`; `@doc:` stub arm not run | thread record; corpus is kvnloo's, not staged locally |
| memory-chain lessons (`001`, `002`, `003`, `004`, `012`, `021`, `022`) | Pre-action governance, derived-artifact revocation, lifecycle cost account, metamorphic admission, concurrency anomalies, delivery-not-storage, trust ladder, temporal-form evidence, scope enforcement, anti-bottleneck doctrine | `CHAIN-LESSONS.md`, `LIFECYCLE.md` |
| `enforcement-evidence` (2026-11-29) | UER table: solar `K=-0.222`, llama `K=0.000` with over-policing, blind pass `8/8`; severity is a second axis | `enforcement-evidence/README.md` |
| `hermes-compression-eval` | 3 scrubbed fixtures, 33 hermetic tests, six-dimension compression rubric | `hermes-compression-eval/README.md` |
| `k-recency-gate-kit` | `13,200`-row sweep; fixed `K=10` gate **FAIL**; the fixed-K line is retired | `k-recency-gate-kit/README.md` |

## What the rig actually is

- **Seats:** the WASI bench is **9 — 8 plus the rig** (seat-rig). The wider fleet also includes uConsole R-01 (riscv64), PocketCHIP (armv7l), avrea ×4 (x64/arm64/macOS/Windows), github-ubuntu, github-windows, and WSL2 `seat-win-wsl2`.
- **Runtimes:** CPython 3.8+, WasmEdge, wasm3, Node built-in WASI. The WASI module is one artifact; only the interpreter differs.
- **Instruments:** read-restore envelope + 4-arm, K-recency gate, enforcement-evidence/UER, compression-eval, leak battery, disclosure cells, stale-mutant falsifier, pin framework, seat kit, WASI scorer/xcheck.
- **Methods:** 40 mechanisms / 8 families (canonical `the mechanism catalog`), ACES loop to the knee, pre-registration, cold checkout, blind red-team, independent reader, kernel lineage/CEG/decision ledgers.
- **Doctrine:** boot by running, never by asserting; targeted dispatch by default, sweep as an event; the beam is never on the main fleet; a round that fabricates is a harness fault, never a finding (`drop/rfc143379-20261125-reply-stage/LAB-SIDE-OPERATING-DOCTRINE-20261129.md`).

## Honest limits

- E8's envelope literal is leak-expecting; on the fixed state it prints `UNEXPECTED`. `e8-envelope.sh` is the state interpreter (`ALL-CLEAN`). The battery is a store-level probe with a stubbed `tools.memory_tool`; the tool-layer proof is in the whole-lab record.
- B1 invariance holds for one journal (`78f097a2…`) across CPython and WasmEdge, not across versions or journals.
- The WASI bench's github-windows and WSL `wasirun-node` rows are real runtime-path gaps; avrea-windows is a provisioning failure. None is converted to a green.
- The `46`-session replay corpus is kvnloo's field set (46 sessions / 59 summaries), not staged locally; `hermes-compression-eval` ships 3 fixtures. The metric is next-turn re-read/action recovery, not summary overlap.
- Plugin install via `hermes plugins install` works and enables by name, but the repo-root `plugin.yaml` warning and the doctor id-lookup miss are packaging rows for kvnloo's repo. Doctor passes by path with the seam on `PYTHONPATH`; doc writes still use the host store engine in the adapter.
- The kernel is the carriage, not the evidence. Its schemas are learned by contact; the receipts are the spine. Its test suite needs the `[research]` extras: `352 passed` with them; without them, two pdf-readiness tests fail on the missing optional dependency, not on code.
- Compression-eval's tracked suite is `33/33`; the untracked `fixture-high-density-real.json` contains a maintainer-handle PII hit and is excluded until scrubbed. Untracked fixtures are not evidence.
- `the mechanism catalog` passes `validate_run.py` for `whole-lab-verify-20261204`. The repo-wide validator flags `background-review-72269-20261205` for missing worker artifacts — a local run in progress, not a clean-repo failure.
- No public surface has been touched by this strategy run. The 2026-12-05 assembled reply is already posted (`7441120986`); the short update is live (`7452932415`, 2026-12-06 06:22:24 UTC); the measured answer to the finale remains staged and word-gated. The comment is downstream.