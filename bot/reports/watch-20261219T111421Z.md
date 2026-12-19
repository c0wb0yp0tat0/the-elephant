# Backlog watch — 2026-12-19T11:14:21Z

**7 change(s)** across 207 tracked items.

- [#173035](https://github.com/NousResearch/hermes-agent/issues/173035) new in scope: perf(state): compaction tombstones accumulate unboundedly (62% of message rows, FTS-indexed), repeated ~300KB summaries per cycle; archived sessions reclaim nothing; desktop restore fails on multi-generation sessions
- [#173037](https://github.com/NousResearch/hermes-agent/issues/173037) new in scope: [RFC] First-class Agent-to-Agent Protocol &amp; Bidirectional Feedback Loop (OpenCode × Hermes)
- [#173070](https://github.com/NousResearch/hermes-agent/issues/173070) new in scope: [Bug]: Webapp/Desktop frontend: bare session.resume calls in /undo, /retry, /history inline the full transcript instead of the existing slimming paths
- [#173088](https://github.com/NousResearch/hermes-agent/issues/173088) new in scope: Cross-profile file reads fail open: guard should deny at tool/process boundary (single-user Mac, messaging surfaces)
- [#173101](https://github.com/NousResearch/hermes-agent/issues/173101) new in scope: [bug] Context-overflow errors are unrecoverable: same-size retry + 600s compression ceiling = permanent deadlock
- [#173070](https://github.com/NousResearch/hermes-agent/issues/173070) comment created — **teknium1** Tracked in #163051 · HADESK-1104.
- [#173070](https://github.com/NousResearch/hermes-agent/issues/173070) issue labeled — **argus-nous[bot]** 

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `440b4481416c6736…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0