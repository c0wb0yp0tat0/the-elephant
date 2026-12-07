# Backlog watch — 2026-12-07T11:32:44Z

**1 change(s)** across 71 tracked items.

- [#164855](https://github.com/NousResearch/hermes-agent/issues/164855) comments 2→3 — **teknium1**: /review fix pushed (head `bd332fb5`):

1. **`error_classifier.py`: explicit `context_window_exceeded` code lost to generic `INVALID_REQUEST_BODY` wording** → VALID, fixed in `bd332fb5`: the overflow-code check now precedes the malformed-bod

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.14s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `3ac60220c50fe88b…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0