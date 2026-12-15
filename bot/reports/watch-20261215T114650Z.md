# Backlog watch — 2026-12-15T11:46:50Z

**9 change(s)** across 155 tracked items.

- [#169875](https://github.com/NousResearch/hermes-agent/issues/169875) new in scope: Iterative compaction summary snowballs: previous summary re-injected up to 160K chars with "PRESERVE all", no output telemetry, and the first user message is cut to 4K
- [#169987](https://github.com/NousResearch/hermes-agent/issues/169987) new in scope: Human messages queue behind bot chatter: need a priority/interrupt lane for busy or compressing sessions
- [#170071](https://github.com/NousResearch/hermes-agent/issues/170071) new in scope: [Bug]: /compress on a resident gateway session ignores a context-engine plugin whose engine subclasses ContextCompressor
- [#170084](https://github.com/NousResearch/hermes-agent/issues/170084) new in scope: [Bug]: A dispatched turn's memory query is the whole envelope, so a provider with a query cap returns no recall
- [#170107](https://github.com/NousResearch/hermes-agent/issues/170107) new in scope: [Bug]: Slack [Thread context] re-injects own assistant replies after every user message and leaves inline &lt;@U...&gt; user mentions as raw IDs
- [#170111](https://github.com/NousResearch/hermes-agent/issues/170111) new in scope: [Bug]: memory tool patch ops fail under strict tool-call modes — schema marks content optional, validator requires it
- [#170303](https://github.com/NousResearch/hermes-agent/issues/170303) new in scope: [Bug]: Desktop — transcript hydration/pagination drops text on &gt;120-row turns, compacted sessions (id vs display_order inversion), and memory-window eviction wiping cursorBacked/nextCursor
- [#164568](https://github.com/NousResearch/hermes-agent/issues/164568) updated 2026-12-15T11:46:23Z
- [#164568](https://github.com/NousResearch/hermes-agent/issues/164568) pr-review created — **teknium1** 

## Rig receipts

- `proto` exit=0 — 33 passed in 0.07s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `b8ed584997d52670…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0