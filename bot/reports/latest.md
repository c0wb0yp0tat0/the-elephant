# Backlog watch — 2026-12-14T00:19:58Z

**12 change(s)** across 143 tracked items.

- [#168901](https://github.com/NousResearch/hermes-agent/issues/168901) new in scope: [Bug]: machinery-turn replies that open with [SILENT] are delivered; a degenerate [SILENT]buffer run is replayed until the stream dies
- [#169167](https://github.com/NousResearch/hermes-agent/issues/169167) new in scope: [Bug]: claude-fable-5-2 instant first-turn cyber refusals on benign prompts (Dec 12 onset, memory-cluster correlated)
- [#169173](https://github.com/NousResearch/hermes-agent/issues/169173) new in scope: [Compression] Cumulative compaction carriers all fold into the absorbed head row's display_order group — oldest-first display reads project the last carrier first and hide the original question
- [#169218](https://github.com/NousResearch/hermes-agent/issues/169218) new in scope: [Bug]: Compressed chats expose physical tip ids — canonical clients get "invalid session snapshot"
- [#169236](https://github.com/NousResearch/hermes-agent/issues/169236) new in scope: Memory sync re-redacts the whole transcript every turn, holding the GIL for seconds on long sessions
- [#169242](https://github.com/NousResearch/hermes-agent/issues/169242) new in scope: kanban: worker context truncates long task bodies without pointing to kanban_show for the full text
- [#169295](https://github.com/NousResearch/hermes-agent/issues/169295) new in scope: [Bug]: Kanban memory hooks flatten operator-authored card text into the dispatcher prompt
- [#169342](https://github.com/NousResearch/hermes-agent/issues/169342) new in scope: Fixture text becomes durable user memory: an invented medication survived 8 months, 4 stores and 5 models
- [#169351](https://github.com/NousResearch/hermes-agent/issues/169351) new in scope: Desktop live voice re-speaks earlier answers after an in-place context compaction during a call
- [#169395](https://github.com/NousResearch/hermes-agent/issues/169395) new in scope: Missing context-length pin is silent: probe re-runs every turn, the user is never told to pin it, and real usage is never used to learn a floor
- [#169434](https://github.com/NousResearch/hermes-agent/issues/169434) new in scope: Compaction re-states user turns into the session store as duplicate rows (image-carrying messages; #131104 fixes incomplete)
- [#169436](https://github.com/NousResearch/hermes-agent/issues/169436) new in scope: [Bug]: Ollama /api/show parser ignores serving_context_length and fails on scientific-notation num_ctx (e.g. 1.048576e+06)

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `99309b0586c0d762…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0