# Backlog watch — 2026-12-16T16:12:09Z

**3 change(s)** across 173 tracked items.

- [#170920](https://github.com/NousResearch/hermes-agent/issues/170920) new in scope: docs: memory is refreshed at compaction prompt rebuilds, not only "in the next session"
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) new in scope: [Bug]: prepare_ahead (default on since f0c5acbde9) splices undersized summaries, so compression reclaims ~1-5% and hits attempts_exhausted:3
- [#171054](https://github.com/NousResearch/hermes-agent/issues/171054) new in scope: [Bug]: SQLite display read appends merged non-summary assistant notices after the final reply on compaction

## Rig receipts

- `proto` exit=0 — 33 passed in 0.07s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `a07095c314cc26e8…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0