[← map](NAVIGATION.md) · [strategy](STRATEGY.md) · [stack](STACK.md) · [rig evidence](RIG.md) · [run record](run-record.md) · [kernel](kernel/)

# Plan — Failure-as-Memory + Governed State (2026-12-06)

**The strategy is `STRATEGY.md`. The stack is `STACK.md`. The evidence is `RIG.md`.** This page is the execution order. The public comment is downstream of these receipts.

## Phase 0 — close the RFC small (Track A)

- `#141876` + `#121` chokepoints + the `#118` minimal seam; lean `@doc:` only if it wins the arena replay.
- Verified on this host: E8 battery **0/8 leaks**, **82** head tests pass, pin **34/34**. `#141876` remains open (`P2`, 0 reviews); local pin + `git am` is the path until it lands.
- Exit: core ask frozen; no new concepts added to `#143379`.

## Phase 1 — harden the plugin route (Track B)

- `kvnloo/hermes-memory-chain` `port/v0.1`: `chain_core.py` pure stdlib + `hermes_adapter.py`; **47/47 tests** and `validate ok: true`, `0 warnings` on this host.
- Next: activate CI, test `hermes plugins install`, extract the atomic-write callback, trial on `3oltan-seo`'s contour.
- Exit: the plugin is a reference adapter, not a fork of core logic.

## Phase 2 — stand up the fresh repo (Track C)

- Working name `failure-as-memory` (maintainer's call). DP1–DP3 pure-stdlib core; schema; adapters (Hermes/CLI/MCP/WASI); can't-do list; cold tests; kernel lineage/CEG/decision ledgers.
- Exit: the same bytes run cold and under WASI with identical receipts.

## Phase 3 — failure-origin + pre-action enforcement (Track C)

- Failure-origin record schema, failure-time lookup, origin-authority planes, tombstones, revocation.
- Exit: lookup rate `>6.4%`, silent move-on `<41.5%`, resurrection `0`.

## Phase 4 — field and bench (Track D)

- `3oltan-seo` contour, fleet matrix, `46`-session replay scored on next-turn re-read/action recovery, independent red-team, ACES loop to the knee.
- Exit: every success criterion in `STRATEGY.md` has a receipt.

## Phase 5 — the comment

- Written from the receipts, staged, word-gated. Not a deliverable of this repo.

## Immediate next actions (real work)

1. Obtain kvnloo's frozen `46`-session / `59`-summary replay set (or his runner) and pre-register the next-turn recovery metric. Local sessions are not a substitute.
2. Draft the DP1–DP3 schema + `Host` interface in a scratch branch; run the cold and WASI tests before any adapter. **Probe done:** `proto/` passes `18/18` with `chain_core` imported as a dependency from `memory-chain/` (`verification/proto-tests.log`). Next: expand the schema and benchmark the indexed store.
3. Pre-register the fleet/WASI bench for the new core; keep the Windows gaps as named rows.
4. Only then write the comment.