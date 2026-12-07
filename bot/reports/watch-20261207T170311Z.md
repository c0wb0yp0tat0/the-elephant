# Backlog watch — 2026-12-07T17:03:11Z

**3 change(s)** across 73 tracked items.

- [#165634](https://github.com/NousResearch/hermes-agent/issues/165634) new in scope: Compaction drops skill_view file_path from pruned markers and drops steer messages from the verbatim user section
- [#164161](https://github.com/NousResearch/hermes-agent/issues/164161) comments 1→2 — **sertugkaya**: Tested this against the Upstash provider (upstash-hermes-memory 0.2.2, PR head 125bf68). Review writes reach the provider on this PR and never on main.

The PR's test file: 4 passed on the head, 3 failed / 1 passed on main d398823. It also 
- [#165634](https://github.com/NousResearch/hermes-agent/issues/165634) issue labeled — **argus-nous[bot]** 

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.17s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `94fa0ff257a6cb24…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0