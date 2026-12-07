# Backlog watch — 2026-12-07T18:34:16Z

**1 change(s)** across 73 tracked items.

- [#141876](https://github.com/NousResearch/hermes-agent/issues/141876) comments 16→17 — **kvnloo**: Restoring `action='read'` under `_file_lock` while routing both error hints (`closest_entries`/`matches`) and success echoes through `_scrub_withheld` closes the asymmetry cleanly without mutating the live store. One housekeeping note: the 

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.17s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `e3805f02c4327146…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0