# Backlog watch — 2026-12-07T02:39:28Z

**9 change(s)** across 69 tracked items.

- [#165079](https://github.com/NousResearch/hermes-agent/issues/165079) new in scope: Known-provider base_url skips /models probe; falls back to 256K even when endpoint metadata cache holds the correct window
- [#165090](https://github.com/NousResearch/hermes-agent/issues/165090) new in scope: [Feature]: Raise or configure the four-job compression limit for concurrent sessions
- [#165091](https://github.com/NousResearch/hermes-agent/issues/165091) new in scope: [Feature]: Public validation before a built-in compression candidate commits
- [#165180](https://github.com/NousResearch/hermes-agent/issues/165180) new in scope: [Feature]: Public config schema API for memory provider plugins
- [#165229](https://github.com/NousResearch/hermes-agent/issues/165229) new in scope: sync_status shows stale 'local_events' count after successful push
- [#165237](https://github.com/NousResearch/hermes-agent/issues/165237) new in scope: Local endpoint probe-down falls through to hardcoded catalog ('qwen' → 131072) with INFO-only logging — sessions compress at ~105k despite a 512K server
- [#165251](https://github.com/NousResearch/hermes-agent/issues/165251) new in scope: [Bug]: kanban stop-guard false protocol_violation after context compression prunes the terminal handoff call
- [#165277](https://github.com/NousResearch/hermes-agent/issues/165277) new in scope: [Bug]: Compaction silently truncates summaries that quote the end marker
- [#165277](https://github.com/NousResearch/hermes-agent/issues/165277) issue opened — **mediaogre** 

## Rig receipts

- `read-restore` exit=None — skipped (instrument not present on this host)
- `wasi-case-table` exit=None — skipped (instrument not present on this host)
- `proto` exit=0 — 24 passed, 1 skipped in 0.16s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `90849c66f0518b6d…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0