# Backlog watch — 2026-12-27T09:06:57Z

**5 change(s)** across 293 tracked items.

- [#177073](https://github.com/NousResearch/hermes-agent/issues/177073) new in scope: [Bug]: _looks_like_stream_drop matches bare 'sse' inside 'processed', misclassifying compression_deferred as stream_drop
- [#177091](https://github.com/NousResearch/hermes-agent/issues/177091) new in scope: [feature] fact_store: provenance-ranked replace-gate (memory-poisoning defense)
- [#177109](https://github.com/NousResearch/hermes-agent/issues/177109) new in scope: [Bug]: Compaction recovery pointers name `session_search` even when the session cannot call it
- [#177119](https://github.com/NousResearch/hermes-agent/issues/177119) new in scope: compaction: unbounded archive_list_for_summary bloats committed summaries to 40-75KB in tool-heavy sessions
- [#177172](https://github.com/NousResearch/hermes-agent/issues/177172) new in scope: [Bug]: background_review.extra_tools admits memory-provider tools, but the review fork can't execute them (Unknown tool)

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `4d5c6987f61a5a2b…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0