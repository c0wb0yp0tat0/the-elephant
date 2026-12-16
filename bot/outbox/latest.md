# Backlog watch — 2026-12-16T23:10:33Z

**4 change(s)** across 177 tracked items.

- [#171120](https://github.com/NousResearch/hermes-agent/issues/171120) new in scope: Background process heartbeats run memory recall and retain as if they were user turns
- [#171202](https://github.com/NousResearch/hermes-agent/issues/171202) new in scope: Memory prefetch times out at hard-coded 8.0s (_EXTERNAL_PREFETCH_TIMEOUT_S), causing turns to run without recalled context
- [#171232](https://github.com/NousResearch/hermes-agent/issues/171232) new in scope: [Bug]: Codex app-server turns discard streamed assistant text on cancel/crash and fail on post-turn compaction errors
- [#171272](https://github.com/NousResearch/hermes-agent/issues/171272) new in scope: Session pin re-asserts after /new: unpin lineage (compression-only CTE) disagrees with pin inheritance

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `d940166bfad6af8e…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0