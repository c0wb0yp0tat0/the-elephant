# Backlog watch — 2026-12-20T17:36:58Z

**10 change(s)** across 225 tracked items.

- [#173610](https://github.com/NousResearch/hermes-agent/issues/173610) new in scope: [Bug]: Gateway hygiene compaction can mark a read chat unread with no new reply
- [#173645](https://github.com/NousResearch/hermes-agent/issues/173645) new in scope: [Bug]: Reply-anchor guard re-inserts the whole previous turn after mid-turn compaction → compaction ineffective → "blocked:ineffective" → Context length exceeded
- [#173652](https://github.com/NousResearch/hermes-agent/issues/173652) new in scope: [Bug]: RoomLink dispatch permanently 403 admission_conflict after a room session's first auto-compression
- [#173654](https://github.com/NousResearch/hermes-agent/issues/173654) new in scope: [P1][Data Integrity] Switching model mid-session wipes the whole conversation context: the next turn is treated as the session's first message, and /compress fails with error_revision_conflict
- [#173656](https://github.com/NousResearch/hermes-agent/issues/173656) new in scope: [Bug]: Gemini 4 Neon misses EOS in long post-compaction Kanban sessions, leaking blank_turn:true and fabricated OUT-OF-BAND / [kanban] user turns into state.db
- [#173657](https://github.com/NousResearch/hermes-agent/issues/173657) new in scope: feat(kanban): bound kanban_comment body to the worker-context cap and add an attachment parameter
- [#173680](https://github.com/NousResearch/hermes-agent/issues/173680) new in scope: [Bug]: browser_* tools bypass identical-call hard stop; steer-only guardrail allows unbounded fixed-point loops (46 -&gt; 144 identical calls observed)
- [#173686](https://github.com/NousResearch/hermes-agent/issues/173686) new in scope: Committed no-op /compress records carry only seed-default telemetry with hermes-lcm engine (no failure_class, no effect fields)
- [#166953](https://github.com/NousResearch/hermes-agent/issues/166953) comments 0→1 — **timothychare**: Same failure class on a discrete GPU (RTX 3090 24 GB, CUDA, llama.cpp b12969, Hermes v1.0.2).

Qwen4-35B-A3B-UD-IQ4_XS (MTP, n-cpu-moe 10) loaded at 96K, 144K and 216K. Growth then granted 324K (`growth_decision` rung 216K -&gt; 324K). The nex
- [#166953](https://github.com/NousResearch/hermes-agent/issues/166953) comment created — **timothychare** Same failure class on a discrete GPU (RTX 3090 24 GB, CUDA, llama.cpp b12969, Hermes v1.0.2).

Qwen4-35B-A3B-UD-IQ4_XS (MTP, n-cpu-moe 10) loaded at 96K, 144K and 216K. Growth then granted 324K (`growth_decision` rung 216K -&gt; 324K). The nex

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `f52dcdea1c62a416…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0