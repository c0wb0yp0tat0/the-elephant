# Backlog watch — 2026-12-07T17:32:45Z

**1 change(s)** across 73 tracked items.

- [#165607](https://github.com/NousResearch/hermes-agent/issues/165607) comments 0→1 — **Cemilcanoz**: Hi! I looked into how `detect_local_server_type()` and `_query_local_context_length_uncached()` interact here and have a targeted fix.

To avoid changing `detect_local_server_type()` or adding probe traffic for proxies that already report t

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.24s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `018b9c2d703a1742…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0