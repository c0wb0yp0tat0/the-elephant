# Backlog watch — 2026-12-16T05:24:25Z

**15 change(s)** across 170 tracked items.

- [#170180](https://github.com/NousResearch/hermes-agent/issues/170180) new in scope: [Bug]: Saving a native checkpoint scans inactive message history inside the SQLite write transaction
- [#170436](https://github.com/NousResearch/hermes-agent/issues/170436) new in scope: [Bug]: Desktop Bot Chat #2 continuation resolves @mentions but message_agent is missing after compaction
- [#170499](https://github.com/NousResearch/hermes-agent/issues/170499) new in scope: [Bug]: Auto-compaction completion is never logged; provider client cache-evict retires the connection ~3.5 min into a compaction (silent, unauditable)
- [#170504](https://github.com/NousResearch/hermes-agent/issues/170504) new in scope: [Bug]: Auto-compaction silently stops firing when the session is over threshold; correlated with repeated session-state reloads (orphaned-lease reclaim) desyncing the compression trigger
- [#170555](https://github.com/NousResearch/hermes-agent/issues/170555) new in scope: Compression degenerates into a silent no-op loop on long tool-loop chat sessions: last-user anchor starves the window, yield-gate skip resets the no-progress streak, stall breaker never trips (60% of 1,376 attempts over 5.3 days)
- [#170560](https://github.com/NousResearch/hermes-agent/issues/170560) new in scope: [Bug]: Context overflow recovery still runs model compaction after truncating oversized tool results instead of retrying immediately
- [#170566](https://github.com/NousResearch/hermes-agent/issues/170566) new in scope: [Bug]: Preflight context-pressure estimation undercounts dense JSON tool results in tool-heavy sessions
- [#170572](https://github.com/NousResearch/hermes-agent/issues/170572) new in scope: [Bug]: Session transcript repair keeps synthetic missing-tool-result error and drops later real tool result
- [#170623](https://github.com/NousResearch/hermes-agent/issues/170623) new in scope: Preflight sends over-window request when compression is lock-busy → provider 400
- [#170657](https://github.com/NousResearch/hermes-agent/issues/170657) new in scope: [Bug]: /context displays incorrect compression percentage with absolute threshold_tokens override
- [#170665](https://github.com/NousResearch/hermes-agent/issues/170665) new in scope: [Feature]: Structured Context Renewal — agent-authored session succession as a configurable alternative to in-place compression
- [#170686](https://github.com/NousResearch/hermes-agent/issues/170686) new in scope: Session notification turns (kanban, background-process) are submitted with no turn_author, so memory providers store them as the user's words
- [#170697](https://github.com/NousResearch/hermes-agent/issues/170697) new in scope: HTTP 413 on image-heavy turns triggers text-history compression instead of image shrinking
- [#170698](https://github.com/NousResearch/hermes-agent/issues/170698) new in scope: compression_exhausted skips transcript persistence and auto-resets local/Hermex sessions
- [#170699](https://github.com/NousResearch/hermes-agent/issues/170699) new in scope: Bot Chat refuses every cron/bot delivery with admission_conflict after session auto-reset

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `d6be359eda0b466f…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0