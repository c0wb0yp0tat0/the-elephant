# Backlog watch — 2026-12-11T19:37:40Z

**66 change(s)** across 117 tracked items.

- [#164947](https://github.com/NousResearch/hermes-agent/issues/164947) new in scope: voice-live: long spoken requests lose their beginning when delegated
- [#165047](https://github.com/NousResearch/hermes-agent/issues/165047) new in scope: [Feature]: Authenticated attachment admission and consent-controlled document processing
- [#165079](https://github.com/NousResearch/hermes-agent/issues/165079) new in scope: Known-provider base_url skips /models probe; falls back to 256K even when endpoint metadata cache holds the correct window
- [#165090](https://github.com/NousResearch/hermes-agent/issues/165090) new in scope: [Feature]: Raise or configure the four-job compression limit for concurrent sessions
- [#165091](https://github.com/NousResearch/hermes-agent/issues/165091) new in scope: [Feature]: Public validation before a built-in compression candidate commits
- [#165180](https://github.com/NousResearch/hermes-agent/issues/165180) new in scope: [Feature]: Public config schema API for memory provider plugins
- [#165229](https://github.com/NousResearch/hermes-agent/issues/165229) new in scope: sync_status shows stale 'local_events' count after successful push
- [#165237](https://github.com/NousResearch/hermes-agent/issues/165237) new in scope: Local endpoint probe-down falls through to hardcoded catalog ('qwen' → 131072) with INFO-only logging — sessions compress at ~105k despite a 512K server
- [#165251](https://github.com/NousResearch/hermes-agent/issues/165251) new in scope: [Bug]: kanban stop-guard false protocol_violation after context compression prunes the terminal handoff call
- [#165277](https://github.com/NousResearch/hermes-agent/issues/165277) new in scope: [Bug]: Compaction silently truncates summaries that quote the end marker
- [#165429](https://github.com/NousResearch/hermes-agent/issues/165429) new in scope: Desktop renders a compacted (active=0) user message as a composer-styled card at the transcript tail
- [#165607](https://github.com/NousResearch/hermes-agent/issues/165607) new in scope: Context-length auto-detection fails behind llama-swap-style routers: bare /props 404s without a model param, so the llama.cpp probe never runs (256K fallback)
- [#165634](https://github.com/NousResearch/hermes-agent/issues/165634) new in scope: Compaction drops skill_view file_path from pruned markers and drops steer messages from the verbatim user section
- [#165708](https://github.com/NousResearch/hermes-agent/issues/165708) new in scope: [Bug]: Auxiliary compression summary stream ignores configured stale_timeout_seconds and local_stream_stale_timeout
- [#165748](https://github.com/NousResearch/hermes-agent/issues/165748) new in scope: [Bug]: Todo revision goes backwards after context compression, so the App drops new todo updates and keeps showing the old list
- [#165919](https://github.com/NousResearch/hermes-agent/issues/165919) new in scope: Evict the largest plugin system-prompt sections first when the aggregate budget is exceeded, and surface skipped sections to the user
- [#166005](https://github.com/NousResearch/hermes-agent/issues/166005) new in scope: memory tool: patch op always fails ('content is required'); add/remove work
- [#166157](https://github.com/NousResearch/hermes-agent/issues/166157) new in scope: Feature request: let Dictator reuse the Hermes already installed on the same Mac (one agent, many frontends)
- [#166199](https://github.com/NousResearch/hermes-agent/issues/166199) new in scope: [Bug]: WebApp can keep stale context usage after a committed manual compaction loses its RPC reply
- [#166244](https://github.com/NousResearch/hermes-agent/issues/166244) new in scope: Desktop chat shows 60-120s of silent 'thinking' with no progress output during long turns
- [#166270](https://github.com/NousResearch/hermes-agent/issues/166270) new in scope: [Bug/Design]: Bot Chat has no lifecycle: system traffic, user conversation and history share one unmanageable forever-chat
- [#166390](https://github.com/NousResearch/hermes-agent/issues/166390) new in scope: [Bug]: Context compression loops with zero progress (would_grow / blocked:ineffective) when provider prompt_tokens far exceeds local estimate
- [#166412](https://github.com/NousResearch/hermes-agent/issues/166412) new in scope: [Bug]: Session resume and /compress ignore persisted session-level context_length overrides in sessions.model_config
- [#166429](https://github.com/NousResearch/hermes-agent/issues/166429) new in scope: [Bug]: Responses API replay unconditionally strips rs_* item id from reasoning items carrying encrypted_content
- [#166564](https://github.com/NousResearch/hermes-agent/issues/166564) new in scope: [feature] Model-independent MEMORY.md write protocol: fold-dedup, advisory near-dup hint, lossless shrink-archive
- [#166565](https://github.com/NousResearch/hermes-agent/issues/166565) new in scope: [feature] Compression resilience: consecutive-failure fuse + provider-agnostic prompt-too-long summary retry (both flag-off)
- [#166638](https://github.com/NousResearch/hermes-agent/issues/166638) new in scope: [Feature]: Plugin hook with provider-reported context usage and effective compression threshold after each turn
- [#166696](https://github.com/NousResearch/hermes-agent/issues/166696) new in scope: Auxiliary chat stream ignores typed thinking content blocks, so the compression watchdog kills live Mistral summaries ("produced no output within ...")
- [#166783](https://github.com/NousResearch/hermes-agent/issues/166783) new in scope: Plugin seams for warm idle compaction: cache window accessor and a replay-capable `ctx.llm`
- [#166795](https://github.com/NousResearch/hermes-agent/issues/166795) new in scope: [Bug]: Agent-written persistent content (memory entries and documents) keeps being served as current after the fact changed, even when marked as refuted, and older copies are not consulted
- [#166805](https://github.com/NousResearch/hermes-agent/issues/166805) new in scope: In-place compaction stores the model-view timestamp prefix as the user's message text
- [#166836](https://github.com/NousResearch/hermes-agent/issues/166836) new in scope: [Feature]: opencode-go's Responses endpoint rejects store=true — WebSocket is the only path to incremental continuation
- [#166854](https://github.com/NousResearch/hermes-agent/issues/166854) new in scope: Desktop shows "Branched from &lt;parent&gt;" on compression continuations (forkParentId falls back to parent_session_id)
- [#166878](https://github.com/NousResearch/hermes-agent/issues/166878) new in scope: Gateway crashes (exit code 2) when mem0/spaCy tries to runtime-download en_core_web_sm in pip-less env
- [#166884](https://github.com/NousResearch/hermes-agent/issues/166884) new in scope: Desktop transcript drops agent replies after in-place compression — compacted messages vanish from view instead of rendering collapsed
- [#166919](https://github.com/NousResearch/hermes-agent/issues/166919) new in scope: Auxiliary model selection: consult `resolve_aux_model()` beyond title generation, and allow `prefer_fast_model` for compression
- [#166953](https://github.com/NousResearch/hermes-agent/issues/166953) new in scope: [Bug]: Window planner over-grants context on UMA iGPUs — qwen4exp granted 1M window × 4 slots → radv OOM → vk::DeviceLostError → hard 500; no window-cap lever and no shrink-retry on load failure
- [#166972](https://github.com/NousResearch/hermes-agent/issues/166972) new in scope: [Bug]: Doc-code drift in bundled hermes-agent skill references (delegation resumability, curator prune-only backups, compression small-context floor)
- [#167025](https://github.com/NousResearch/hermes-agent/issues/167025) new in scope: [Bug]: Hwiki incorrectly reported as unavailable when optional QMD dependency is missing
- [#167089](https://github.com/NousResearch/hermes-agent/issues/167089) new in scope: [Bug]: Desktop shows no compression after a hygiene pass (hygiene_hard_message_limit path) and mixes estimated with real token counts
- [#167158](https://github.com/NousResearch/hermes-agent/issues/167158) new in scope: Desktop: compaction drops the active task in a steered turn, then reports it complete
- [#167205](https://github.com/NousResearch/hermes-agent/issues/167205) new in scope: Background idle compaction never covers chats idle across a gateway restart (agent cache empty)
- [#167229](https://github.com/NousResearch/hermes-agent/issues/167229) new in scope: Feature request: a webhook-specific mark for a cron run an external event fired
- [#167307](https://github.com/NousResearch/hermes-agent/issues/167307) new in scope: [Bug]: Truncated-tool-call retry raises max_tokens past a local server's cap (131072 &gt; 65536), and the 400 is then reported as "This chat is too long" for an 18k-token chat
- [#167355](https://github.com/NousResearch/hermes-agent/issues/167355) new in scope: [Bug]: ErrorBoundary misses useClientLookup Key-not-found fix from #164458 — persisted message ids still crash renderer
- [#167361](https://github.com/NousResearch/hermes-agent/issues/167361) new in scope: copilot-acp: new agy session per model call, and compression.threshold not applied
- [#167412](https://github.com/NousResearch/hermes-agent/issues/167412) new in scope: Desktop: past sessions resurface as "recent" after context compaction
- [#167694](https://github.com/NousResearch/hermes-agent/issues/167694) new in scope: Bot Mode persona bots: character sheets land in the 2200-char curated memory while SOUL.md stays a stub
- [#167717](https://github.com/NousResearch/hermes-agent/issues/167717) new in scope: [Bug]: session lifecycle — archive has no undo, --resume + -z returns invalid_params, message_count is stale, optimize can never take the store
- [#167773](https://github.com/NousResearch/hermes-agent/issues/167773) new in scope: [Bug]: Compression usage anchor trusts cumulative provider prompt_tokens and compacts tiny transcripts
- [#167984](https://github.com/NousResearch/hermes-agent/issues/167984) new in scope: [Bug] Lost turn fenced on compression-lineage root is unrecoverable: /discard says 'Nothing to discard', CLI returns admission_conflict, only /reset works
- [#168059](https://github.com/NousResearch/hermes-agent/issues/168059) new in scope: [Bug]: memory provider shows "unavailable" although it imports fine — dependencies_installed compares an extras=[] stamp against the plugin-dir stamp
- [#168074](https://github.com/NousResearch/hermes-agent/issues/168074) new in scope: Qwen models fail with "conversation too long" and ctx -- (request never sent to Ollama)
- [#168083](https://github.com/NousResearch/hermes-agent/issues/168083) new in scope: [Feature]: Unknown-reference reflex — search past chats and memory before answering 'I don't know'
- [#168143](https://github.com/NousResearch/hermes-agent/issues/168143) new in scope: Configurable ceiling for re-sent tool screenshots (local VLMs run out of context long before 20)
- [#168161](https://github.com/NousResearch/hermes-agent/issues/168161) new in scope: Goal mode needs a coherent worker/judge contract: feedback, evidence continuity, and bounded overhead
- [#168172](https://github.com/NousResearch/hermes-agent/issues/168172) new in scope: [Bug]: Gateway deadlock (exit 75): load_gateway_config waits on the plugin discovery lock under YAML_ENV_LOCK while a memory provider's collect() holds it and waits on YAML_ENV_LOCK
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) new in scope: [Bug]: a fail-safe plugin disable during update reports success and leaves no signal (v1.0.2, 750c82d8)
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue opened — **darrendpajti-hermes** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 
- [#168262](https://github.com/NousResearch/hermes-agent/issues/168262) issue labeled — **argus-nous[bot]** 

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `8e1de8a744f64430…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0