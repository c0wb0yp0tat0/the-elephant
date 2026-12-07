# Failure-as-Memory + Governed State

**Private strategy and stack repo.** The elephant xngg1021 named is a fresh, harness-neutral home for failure-origin memory and governed state — not a bigger `MEMORY.md`, and not a comment. The strategy is in [STRATEGY.md](STRATEGY.md), the stack in [STACK.md](STACK.md), and the evidence in [RIG.md](RIG.md).

**Read it rendered:** [index.html](index.html) is the hub. Every document has a human-readable HTML twin; the markdown sources sit next to them.

## The strategic choice

- **Track A — core safety floor:** `#141876` + `#121` chokepoints + the `#118` minimal seam. Small, surgical, and frozen.
- **Track B — plugin route:** `kvnloo/hermes-memory-chain` `port/v0.1`, already split into pure-stdlib `chain_core.py` + thin `hermes_adapter.py`. Verified here: **47/47 tests**, `validate ok: true`, **0 warnings**.
- **Track C — fresh repo:** Failure-as-Memory + Governed State, with an indexed schema from day one, failure-origin/cross-card wall ledgers (`#115–#116`), origin-authority planes, enforced tombstones, and pre-action guards.
- **Track D — field and bench:** `3oltan-seo`'s contour, the fleet, the WASI bench, the `46`-session replay, ACES to the knee.

## Verified on this host (2026-12-06)

- Read restore: `3ff6aee4…` GREEN-GREEN-GREEN-RED; `9e45b168…` ALL PASS; `4fa0d60a…` UNCHANGED.
- K-recency gate: `f4b47c10…` RECEIPT MATCH: CONFIRMED — verdict **FAIL** (the fixed-K line is retired).
- WASI: **9 seats — 8 plus the rig**; `wasi-ok` under WasmEdge and Node; case table **7/7** under both. Native Windows host `seat-win-wsl2` (WSL2): **KITTED**, attack battery **14/14**, `SEAT_RECEIPT 9bf2a76c…`; its `wasirun-node` row is the named Windows-stratum gap.
- Plugin route: **47 passed**, `ok: true`, **0 warnings**.
- E8 safety floor: **0/8 leaks**, **82 tests passed**, patched store `34973b36…`.
- Pin framework: **34/34** at `1d3048d82d`.
- Kernel: `ok`, **24** MCP tools, **26** schemas.
- Public posting from this strategy run: **none** — the 2026-12-05 assembled reply is already live (`7441120986`); the short update is live (`7452932415`, 2026-12-06 06:22:24 UTC); the measured answer to the finale is staged and word-gated.

## Boundary

The RFC closes on the RFC. The `3oltan-seo` pilot is separate. This repo is the strategy and stack for the fresh harness-neutral substrate. The public comment is downstream and word-gated.

## Read next

- [STRATEGY.md](STRATEGY.md) — the strategy, tracks, success criteria, phases
- [STACK.md](STACK.md) — DP1–DP5, repo layout, interfaces, data model, verification stack
- [TRACK-B-KVNLOO.md](TRACK-B-KVNLOO.md) — the fold decision and DP-by-DP mapping onto kvnloo's `port/v0.1`.
- [CHAIN-LESSONS.md](CHAIN-LESSONS.md) — the memory-chain lessons that change the build, with receipts.
- [LIFECYCLE.md](LIFECYCLE.md) — the eight operators and the single cost account.
- [bot/](bot/) — the human-gated backlog watchdog: ETag events, rig verification, kernel receipts, private issue inbox.
- [proto/](proto/) — the DP1–DP3 dependency probe (test suite; see `verification/proto-tests.log`)
- [RIG.md](RIG.md) — the evidence inventory and honest limits
- [PLAN.md](PLAN.md) — execution order and immediate next actions
- [ANSWER.md](ANSWER.md) — the staged comment (downstream, word-gated)
- [run-record.md](run-record.md) — the 40/8 run and its evidence
- [kernel/receipts.json](kernel/receipts.json) — the byte-pins

**Gate:** nothing posts publicly except on the pair's word.