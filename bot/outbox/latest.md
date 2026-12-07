# Backlog watch — 2026-12-07T06:50:55Z

**2 change(s)** across 70 tracked items.

- [#165359](https://github.com/NousResearch/hermes-agent/issues/165359) new in scope: [Bug]: Desktop transcript reads the stored (ancestor) session id forever — long-running chats freeze at pre-compaction content after restart
- [#165359](https://github.com/NousResearch/hermes-agent/issues/165359) comment created — **rickchangtw** Additional data point from the same environment (author follow-up): the desktop sidebar compounds the freeze, because the sessions list API (`hermes_cli/web_routers/sessions.py`, ~line 408) returns the `sessions.title` column and never `dis

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.17s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `68a09a031c2ccee5…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0