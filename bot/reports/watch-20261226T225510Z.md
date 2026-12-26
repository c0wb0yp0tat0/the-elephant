# Backlog watch — 2026-12-26T22:55:10Z

**2 change(s)** across 288 tracked items.

- [#174746](https://github.com/NousResearch/hermes-agent/issues/174746) comments 1→2 — **tozes**: One more case for item 1 after #174912: a `turn.before_start` subscriber that only observes can stop a turn with a **single history entry**. It doesn’t take a long chat or deep nesting.

I reproduced this on clean v1.1.0 and v1.1.1 with bot
- [#174746](https://github.com/NousResearch/hermes-agent/issues/174746) comment created — **tozes** One more case for item 1 after #174912: a `turn.before_start` subscriber that only observes can stop a turn with a **single history entry**. It doesn’t take a long chat or deep nesting.

I reproduced this on clean v1.1.0 and v1.1.1 with bot

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `8f98718f1bbd7258…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0