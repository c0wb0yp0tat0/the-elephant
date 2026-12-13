# Backlog watch — 2026-12-12T20:18:17Z

**10 change(s)** across 130 tracked items.

- [#168480](https://github.com/NousResearch/hermes-agent/issues/168480) new in scope: plugin-catalog/hindsight.yaml pins a plugin commit whose default OpenAI model (gpt-5-nano) is retired; new installs silently lose all memory saves
- [#168515](https://github.com/NousResearch/hermes-agent/issues/168515) new in scope: [Bug]: Gateway /context displays the session model but looks up its window on the default provider when no agent is resident
- [#168519](https://github.com/NousResearch/hermes-agent/issues/168519) new in scope: [Bug]: Desktop drops a settled reply at turn completion when a mid-turn compaction renumbered its row (guard checks only rowId &lt;= page max)
- [#168523](https://github.com/NousResearch/hermes-agent/issues/168523) new in scope: [Bug]: compression silently skipped when SessionDB lacks the cooldown raw-row reader
- [#168545](https://github.com/NousResearch/hermes-agent/issues/168545) new in scope: [Bug]: fact_store tool-call arguments arrive as well-formed JSON missing the required `content` field (provider-dependent; suggest partial-argument detection)
- [#168600](https://github.com/NousResearch/hermes-agent/issues/168600) new in scope: [Bug]: The 300 s ws-orphan reap releases a desktop/webapp chat's agent before the cache-edge scan can see it — edge compaction never runs
- [#168661](https://github.com/NousResearch/hermes-agent/issues/168661) new in scope: Desktop chat pane: messages render reverse-chronological and recent turns vanish after context compression
- [#168827](https://github.com/NousResearch/hermes-agent/issues/168827) new in scope: Desktop webapp: preview.act stranded after compression rotates the runtime session id (mirror of #121609, window.read only)
- [#168841](https://github.com/NousResearch/hermes-agent/issues/168841) new in scope: [Feature]: Persistent agents within one profile, with per-agent models and scoped memory
- [#168855](https://github.com/NousResearch/hermes-agent/issues/168855) new in scope: --ignore-rules` does not skip memory: default toolset re-enables MEMORY.md/USER.md injection (privacy)

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `f019f3e4643c8b7d…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0