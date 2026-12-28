# Backlog watch — 2026-12-28T18:00:26Z

**14 change(s)** across 317 tracked items.

- [#166011](https://github.com/NousResearch/hermes-agent/issues/166011) new in scope: Feature: Queue rejected slash commands instead of blocking mid-turn
- [#177874](https://github.com/NousResearch/hermes-agent/issues/177874) new in scope: [Feature]: Bound first-read context growth when several large skills are loaded in one tool batch
- [#177886](https://github.com/NousResearch/hermes-agent/issues/177886) new in scope: [Bug]: RetainDB write queue leaks JSONDecodeError on corrupt pending.messages_json and aborts provider initialization
- [#177891](https://github.com/NousResearch/hermes-agent/issues/177891) new in scope: [Bug]: Gateway hygiene auto-compression is invisible to Desktop — detached compressor publishes no status.update while it holds the lock for minutes
- [#177912](https://github.com/NousResearch/hermes-agent/issues/177912) new in scope: [Bug]: proactive/cold prune and route-change offload rewrite rows before signed Claude thinking -&gt; 'bound to a different conversation' 400 (Copilot chat_completions)
- [#177924](https://github.com/NousResearch/hermes-agent/issues/177924) new in scope: [Bug]: memory-provider plugin whose manifest name differs from its directory name shows "not enabled" in plugins list while active
- [#177958](https://github.com/NousResearch/hermes-agent/issues/177958) new in scope: [Bug]: TUI compression counter renders cmp N while the TUI guide shows a clamp icon
- [#178013](https://github.com/NousResearch/hermes-agent/issues/178013) new in scope: PM worker cannot start on an MSIX bundle install: PermissionError [WinError 5] instead of a dependency answer
- [#178090](https://github.com/NousResearch/hermes-agent/issues/178090) new in scope: [Bug]: Folding the todo snapshot after compaction drops requests restated in api_content
- [#178091](https://github.com/NousResearch/hermes-agent/issues/178091) new in scope: [Bug]: Compaction restates a repeated steer at its first position, so a withdrawn request reads as the latest
- [#178142](https://github.com/NousResearch/hermes-agent/issues/178142) new in scope: [Bug]: Undoing a reply that was compacted halfway leaves its first steps in the chat
- [#178183](https://github.com/NousResearch/hermes-agent/issues/178183) new in scope: [Feature]: run llm_request middleware for every model call of a turn (step limit, MoA, compaction)
- [#178184](https://github.com/NousResearch/hermes-agent/issues/178184) new in scope: [Feature]: let a plugin see which tools a memory provider brought
- [#178242](https://github.com/NousResearch/hermes-agent/issues/178242) new in scope: Cron: transient compression_deferred turn fails the entire run — scheduler raises on a soft-deferral contract whose recovery ('next message') doesn't exist for cron

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `14e416c13c5f64db…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0