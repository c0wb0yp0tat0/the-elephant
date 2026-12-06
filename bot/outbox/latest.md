# Backlog watch — 2026-12-06T07:29:22Z

**55 change(s)** across 58 tracked items.

- [#160675](https://github.com/NousResearch/hermes-agent/issues/160675) new in scope: [Bug]: A disabled MCP server named like a built-in toolset (e.g. `memory`) strips that toolset from every local/Desktop session
- [#160867](https://github.com/NousResearch/hermes-agent/issues/160867) new in scope: Approve staged skill and memory writes during live voice conversations
- [#160869](https://github.com/NousResearch/hermes-agent/issues/160869) new in scope: [Feature]: Approve staged skill/memory writes without leaving the conversation (CLI subcommand + in-turn owner prompt)
- [#160945](https://github.com/NousResearch/hermes-agent/issues/160945) new in scope: [Bug]: cron agent sessions never get the external memory provider's tools (honcho_*), although the provider registers and activates
- [#160957](https://github.com/NousResearch/hermes-agent/issues/160957) new in scope: Structured improvement memory for harness edits — predicted-versus-observed outcomes under a stable root cause
- [#161163](https://github.com/NousResearch/hermes-agent/issues/161163) new in scope: /memory pending lists staged memory writes, but /memory approve|reject <id> report 'No pending memory write with id' for every listed id
- [#161218](https://github.com/NousResearch/hermes-agent/issues/161218) new in scope: fix(mem0): gateway JSON origin envelope and empty/cron turns are stored as memory facts
- [#161287](https://github.com/NousResearch/hermes-agent/issues/161287) new in scope: hindsight provider: mirrored built-in memory writes never retire the rows they supersede
- [#161520](https://github.com/NousResearch/hermes-agent/issues/161520) new in scope: [Bug]: Multiplexed secondary profiles run with the built-in factory identity - SOUL.md, memory and platform_hints never reach the prompt
- [#161553](https://github.com/NousResearch/hermes-agent/issues/161553) new in scope: Memory hooks refused for the default profile when multiplex_profiles is on (memory_caller_profile_unresolved)
- [#161959](https://github.com/NousResearch/hermes-agent/issues/161959) new in scope: [Bug]: PM dependency discovery ignores managed memory.provider, syncs drop provider deps
- [#161997](https://github.com/NousResearch/hermes-agent/issues/161997) new in scope: [background review] A lesson aimed at a locked skill is never shown: the fork is told to put it in a reply that is not published
- [#162035](https://github.com/NousResearch/hermes-agent/issues/162035) new in scope: THE READ GAP — a safety defect in the memory store
- [#163542](https://github.com/NousResearch/hermes-agent/issues/163542) new in scope: Repeated in-turn compaction has no convergence guard: a turn can compact forever without answering
- [#163662](https://github.com/NousResearch/hermes-agent/issues/163662) new in scope: [Bug]: Route-scoped prompt cap from an aggregator is adopted as the model's context window and persisted — session silently shrinks 1M→100K, then auto-resets
- [#163706](https://github.com/NousResearch/hermes-agent/issues/163706) new in scope: [Bug]: Structural no-op backoff stays armed mid-turn and lets oversized CJK tool loops bypass compression
- [#163780](https://github.com/NousResearch/hermes-agent/issues/163780) new in scope: [Bug]: Codex app-server retains stale thread_id binding after terminal contextWindowExceeded failure
- [#163788](https://github.com/NousResearch/hermes-agent/issues/163788) new in scope: [Bug]: Background idle compaction stays disabled for existing local sessions after enabling global policy
- [#163834](https://github.com/NousResearch/hermes-agent/issues/163834) new in scope: Custom endpoint ignores the exact models.dev entry it already has on disk: qwen4-max resolves to the bare "qwen" catch-all (131,072 instead of 1,000,000)
- [#163835](https://github.com/NousResearch/hermes-agent/issues/163835) new in scope: Custom-endpoint editor cannot clear a stored context_length: blank and explicit null are both no-ops, so an invalid value (1 → below the 64K floor) is permanent from the UI
- [#163964](https://github.com/NousResearch/hermes-agent/issues/163964) new in scope: Compression summaries switch to another language (e.g. Russian) in English sessions; add compression.summary_language
- [#163966](https://github.com/NousResearch/hermes-agent/issues/163966) new in scope: context.engine: <name> silently degrades to the built-in compressor when the engine module has a long docstring (8 KB discovery sniff)
- [#163982](https://github.com/NousResearch/hermes-agent/issues/163982) new in scope: [Bug]: llm_request middleware runs after the reasoning echo pad, so a message-rewriting plugin drops reasoning_content and DeepSeek thinking mode 400s
- [#163995](https://github.com/NousResearch/hermes-agent/issues/163995) new in scope: [Bug]: Auto-reset/compression continuation session does not inherit the parent's user-set title — it gets re-titled by the LLM
- [#164041](https://github.com/NousResearch/hermes-agent/issues/164041) new in scope: [Bug]: context compression summarizes `<untrusted_tool_result>`-wrapped tool results as raw text (failure marker lost, wrapper text leaks into the fallback summary)
- [#164106](https://github.com/NousResearch/hermes-agent/issues/164106) new in scope: Tracking: storage-area PR reviews and bug triage (Dec 2026)
- [#164124](https://github.com/NousResearch/hermes-agent/issues/164124) new in scope: Context compression: a content-policy-blocked summary should retry on the configured aux fallback chain, not silently degrade
- [#162627](https://github.com/NousResearch/hermes-agent/issues/162627) left scope
- [#162649](https://github.com/NousResearch/hermes-agent/issues/162649) left scope
- [#162783](https://github.com/NousResearch/hermes-agent/issues/162783) left scope
- [#162966](https://github.com/NousResearch/hermes-agent/issues/162966) left scope
- [#163079](https://github.com/NousResearch/hermes-agent/issues/163079) left scope
- [#163479](https://github.com/NousResearch/hermes-agent/issues/163479) left scope
- [#164017](https://github.com/NousResearch/hermes-agent/issues/164017) left scope
- [#164129](https://github.com/NousResearch/hermes-agent/issues/164129) left scope
- [#164161](https://github.com/NousResearch/hermes-agent/issues/164161) left scope
- [#164291](https://github.com/NousResearch/hermes-agent/issues/164291) left scope
- [#164319](https://github.com/NousResearch/hermes-agent/issues/164319) left scope
- [#164387](https://github.com/NousResearch/hermes-agent/issues/164387) left scope
- [#164420](https://github.com/NousResearch/hermes-agent/issues/164420) left scope
- [#164421](https://github.com/NousResearch/hermes-agent/issues/164421) left scope
- [#164450](https://github.com/NousResearch/hermes-agent/issues/164450) left scope
- [#164490](https://github.com/NousResearch/hermes-agent/issues/164490) left scope
- [#164568](https://github.com/NousResearch/hermes-agent/issues/164568) left scope
- [#164591](https://github.com/NousResearch/hermes-agent/issues/164591) left scope
- [#164597](https://github.com/NousResearch/hermes-agent/issues/164597) left scope
- [#164600](https://github.com/NousResearch/hermes-agent/issues/164600) left scope
- [#164608](https://github.com/NousResearch/hermes-agent/issues/164608) left scope
- [#164631](https://github.com/NousResearch/hermes-agent/issues/164631) left scope
- [#164668](https://github.com/NousResearch/hermes-agent/issues/164668) left scope
- [#164740](https://github.com/NousResearch/hermes-agent/issues/164740) left scope
- [#164761](https://github.com/NousResearch/hermes-agent/issues/164761) left scope
- [#164799](https://github.com/NousResearch/hermes-agent/issues/164799) left scope
- [#164830](https://github.com/NousResearch/hermes-agent/issues/164830) left scope
- [#164855](https://github.com/NousResearch/hermes-agent/issues/164855) left scope

## Rig receipts

- `read-restore` exit=None — skipped (instrument not present on this host)
- `wasi-case-table` exit=None — skipped (instrument not present on this host)
- `proto` exit=1 — 1 failed, 17 passed in 0.18s

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0