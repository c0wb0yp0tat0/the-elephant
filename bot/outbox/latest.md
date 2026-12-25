# Backlog watch — 2026-12-25T21:25:40Z

**5 change(s)** across 278 tracked items.

- [#176416](https://github.com/NousResearch/hermes-agent/issues/176416) new in scope: Compression role-flip leaves reasoning keys on user carrier -&gt; strict backends 400 ("reasoning is only valid on assistant messages"), turn wedged non-retryable
- [#176442](https://github.com/NousResearch/hermes-agent/issues/176442) new in scope: [Bug]: 6-9 s pre-turn stall on long-lived chats: reconcile_local_replies scans each compression-lineage segment unindexed
- [#176501](https://github.com/NousResearch/hermes-agent/issues/176501) new in scope: [Feature]: Cron jobs: option to run without memory / user profile (isolated context)
- [#175771](https://github.com/NousResearch/hermes-agent/issues/175771) comments 2→3 — **GeOppenheimer**: Additional aggregate data point on the prepared-compaction timing side. I have not reproduced the exact deferral message above, but our measurements suggest the fixed prepare band is often too narrow for the observed summary latency, which 
- [#175771](https://github.com/NousResearch/hermes-agent/issues/175771) comment created — **GeOppenheimer** Additional aggregate data point on the prepared-compaction timing side. I have not reproduced the exact deferral message above, but our measurements suggest the fixed prepare band is often too narrow for the observed summary latency, which 

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `0085783073d0d4b2…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0