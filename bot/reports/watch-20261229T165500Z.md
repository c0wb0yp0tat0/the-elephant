# Backlog watch — 2026-12-29T16:55:00Z

**3 change(s)** across 329 tracked items.

- [#179043](https://github.com/NousResearch/hermes-agent/issues/179043) new in scope: [Bug]: auxiliary.compression.timeout &gt;= 600 clamps host idle timeout to ceiling, ignoring no_progress_timeout on local servers and starving fallback_chain
- [#179190](https://github.com/NousResearch/hermes-agent/issues/179190) new in scope: Kanban workers hard-fail at finalize on long runs: prepare-ahead compaction races the lock and the soft compression_deferred defer is booked as a crash (exit 1, "owner admission settled failed")
- [#179232](https://github.com/NousResearch/hermes-agent/issues/179232) new in scope: [Bug]: CJK reasoning_content undercounted ~3x in tail budget -&gt; blocked:ineffective overflow &amp; non-functional Desktop Compress button after auto-reset

## Rig receipts

- `proto` exit=0 — 33 passed in 0.08s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `21dca54f34cb9423…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0