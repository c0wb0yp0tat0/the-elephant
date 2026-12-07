# Backlog watch — 2026-12-07T08:04:31Z

**3 change(s)** across 71 tracked items.

- [#165429](https://github.com/NousResearch/hermes-agent/issues/165429) new in scope: Desktop renders a compacted (active=0) user message as a composer-styled card at the transcript tail
- [#165429](https://github.com/NousResearch/hermes-agent/issues/165429) comment created — **yuhengliuleo** ## Root cause found in localStorage

Connected to the desktop renderer over CDP and scanned all 1,408 localStorage entries. The stale card's text was sitting in the **pending-submission store**, not in the transcript:

```
key:   hermes.des
- [#165359](https://github.com/NousResearch/hermes-agent/issues/165359) comments 1→2 — **teknium1**: Checked this on current `main` in a live Desktop (redesigned shell, real gateway, real model). I could not reproduce it there:

- **Default in-place compaction:** after `/compress`, one more turn, and an app restart, reopening the chat from

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.10s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `e03201d20332ddd7…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0