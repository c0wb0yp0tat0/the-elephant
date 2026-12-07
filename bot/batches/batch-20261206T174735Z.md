# Conversion batch — 2026-12-06T17:47:35Z

**55 packet(s)** prepared for human review. No credit taken: each packet names its author.

## #54572 — patch tool (replace mode) can edit the wrong region when old_string is not an exact match

- Author: **MaxFreedomPollard** · Labels: P2, comp/tools, tool/file, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #72269 — [Bug]: Self-improvement review can write a task's unresolved failure up as a confident, validated skill

- Author: **driftpatch** · Labels: P2, comp/agent, tool/skills, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #116673 — feat(memory): let MEMORY.md anchor a chain of documents

- Author: **Finn763** · Labels: P3, comp/agent, comp/tools, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #139606 — feat(tools): seven-stage acceptance pipeline for memory writes (#135039)

- Author: **c0wb0yp0tat0** · Labels: P3, comp/cli, comp/tools, needs-decision, tool/memory, type/feature
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #141876 — fix(memory): restore the read action (the 14-line reversal of 56ee8a5cc6)

- Author: **c0wb0yp0tat0** · Labels: P2, area/compression, comp/cli, comp/tools, tool/memory, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #143379 — RFC: THE DOC-CHAIN SUBSTRATE'S NETWORK — the read, the governance, the compaction

- Author: **c0wb0yp0tat0** · Labels: P4, area/compression, comp/agent, comp/tools, tool/file, tool/memory, type/security
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #162649 — plugin-catalog: update NeoCore to 0.3.14 (multilingual recall, neocore_feedback)

- Author: **VincentPorquet777** · Labels: P3, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162694 — Scripted `hermes chat -q`, Kanban and webhook sessions reach memory providers as `agent_context="primary"`

- Author: **pedroberaldo87** · Labels: P3, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162695 — `@file` / `@folder` contents are synced to memory providers as the user's message

- Author: **pedroberaldo87** · Labels: P3, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162762 — [Feature]: Cross-Device Memory Sync (Work/Home Continuity)

- Author: **andyshi70** · Labels: P3, comp/agent, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162783 — feat(plugin-catalog): add recallic plugin

- Author: **AyishikD** · Labels: P3, area/auth, tool/memory, type/feature
- Fix shape: auth/credential handling (auth.json, provider adapters)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #162966 — test(plugins): conformance suites for platform, memory and context-engine plugin kinds

- Author: **unsupportedpastels** · Labels: P3, tool/memory, type/test
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163006 — hermes memory status reports 'available' while the Hindsight daemon is dead; recall/retain failures are swallowed silently

- Author: **monerostar** · Labels: P2, comp/plugins, os/macos, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163045 — [Bug]: MemoryManager registers provider tools before initialization

- Author: **EntropyEngineer** · Labels: P2, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163079 — fix(agent): refresh memory provider tool routing after initialize

- Author: **Gaurav06Poddar** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163479 — feat(cron,gateway): profile_context opt-out for cron jobs and webhook routes

- Author: **0xthomass** · Labels: P3, platform/webhook, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163517 — `hermes plugins show` reports "not enabled" for bundled / model-provider / active memory-provider plugins that `plugins list` reports as enabled

- Author: **yusten6eo** · Labels: P2, comp/cli, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163712 — Cron output delivered into Bot Chat reaches memory providers as the user's own message

- Author: **domenicomassafra** · Labels: P2, comp/cron, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163824 — [Feature]: post-build (memory-provider / context-engine) tools should follow the default deferral policy, and ignored `defer` names should warn

- Author: **sterman** · Labels: P3, area/config, comp/agent, comp/tools, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163929 — [Feature]: Pass an explicit turn_origin to memory providers

- Author: **raitoxlol** · Labels: P3, area/compression, comp/agent, comp/plugins, tool/memory, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164017 — feat(catalog): add projects-hub

- Author: **Efendiminati** · Labels: P3, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164161 — fix(memory): mirror background-review memory writes to external providers

- Author: **GJMcClintock** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164261 — [Feature]: Supported graceful local Gateway shutdown from a Desktop plugin

- Author: **rumugius** · Labels: P3, comp/gateway, comp/tui-gateway, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164374 — [Bug]: Bedrock context table has no amazon.ergo-1.0 entry — 1M window silently capped to 128K, compaction 8x early

- Author: **TheMadHat** · Labels: P2, area/compression, comp/agent, provider/bedrock, tool/file, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164387 — fix(agent): scope model.ollama_num_ctx to local runtimes and re-derive on switch_model

- Author: **Geelhem** · Labels: P2, area/compression, area/config, area/local-models, provider/ollama, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164392 — [Feature]: Track when a session has read outside content, keep it through compression, and expose it to plugins and memory

- Author: **uni5592427** · Labels: P3, area/compression, area/sessions, comp/agent, tool/delegate, tool/memory, tool/web, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164420 — plugin-catalog: add teresis memory provider

- Author: **raitoxlol** · Labels: P3, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164421 — docs(agents): gate instruction text with checks, and measure whether the rest earns context

- Author: **sageseashop25-lgtm** · Labels: P2, area/compression
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164450 — feat(desktop): a side chat beside the conversation

- Author: **Ricky74192** · Labels: P3, area/compression, area/sessions, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164490 — fix(sessions): follow local reset receipts across Bot Chat reads and delivery

- Author: **loka0001** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164568 — catalog: add Brain Local Memory for personal Hermes chats

- Author: **dakshbhatia** · Labels: P3, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164570 — [Feature]: let shell hooks and plugins start a fresh session with a handoff (context threshold / phase end), incl. Desktop/TUI

- Author: **ernsk** · Labels: P3, area/compression, area/sessions, comp/gateway, comp/tui-gateway, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164579 — [Bug]:

- Author: **prakash-02-dp** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164591 — fix(gateway): a cold local restore rebinds an older segment of its own lineage

- Author: **ruizanthony** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164593 — Compaction: uncapped 'Archived tool output' list can push the summary near the threshold and cause repeated re-compaction

- Author: **A-KH17** · Labels: P2, area/compression, comp/tools, tool/file, type/perf
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164597 — fix(compression): re-arm attempt budget after plugin context-engine compaction

- Author: **CodeSencor** · Labels: P3, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164600 — fix(compression): stop grounding from dropping the task summary on restart resumes

- Author: **OngSoonEe** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164608 — plugin-catalog: holographic 0.39.1

- Author: **itpartypattaya** · Labels: P3, os/windows, tool/memory, tool/web, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164627 — [Bug]: proactive tool-result prune can never commit once the held generation is stale — StaleHeldHistory skip repeats for the process lifetime

- Author: **fedebyes** · Labels: P2, area/compression, comp/agent, type/perf
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164631 — fix(agent): name the session and warn once when the proactive prune goes stale

- Author: **fedebyes** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164668 — fix(verify): resolve verification state across a session's compression lineage

- Author: **MondyPH** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164740 — fix(memory): make external prefetch timeout configurable

- Author: **HanenVit** · Labels: P3, area/config, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164748 — Local runtime: desktop reserve too small on a workstation laptop, and no way to request a smaller context window

- Author: **CyberTron0317** · Labels: P3, area/compression, area/config, area/local-models, comp/cli, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164761 — plugin-catalog: bump hermes-lcm-x to v0.31.2

- Author: **100yenadmin** · Labels: P3, area/compression
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164786 — feat(gateway): a working folder for hosted Group Chats (groups.context workspace)

- Author: **soliman-hub** · Labels: P3, area/sessions, comp/gateway, tool/memory, tool/terminal, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164799 — feat(skills): add optional coldmemory MCP and MemoryProvider skill

- Author: **TayHCode** · Labels: P3, tool/mcp, tool/memory, tool/skills, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164830 — Compaction hooks can tell the summarizer what to keep (pre_compression, salvage #93391)

- Author: **teknium1** · Labels: P3, area/compression, area/config, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164855 — Gateways that report 'context too long' only in the error code now compress and retry instead of failing the turn

- Author: **teknium1** · Labels: P2, area/compression, provider/openai, provider/other, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164919 — [Bug]: Opening one long-lineage session in Desktop freezes every REST endpoint — the lineage transcript read loads all segments with no LIMIT, and the retries starve the default executor

- Author: **Ryfferty** · Labels: P2, area/compression, area/sessions, comp/cli, type/perf
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164947 — voice-live: long spoken requests lose their beginning when delegated

- Author: **krj56** · Labels: P2, area/compression, comp/desktop, tool/delegate, tool/tts, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164950 — fix(voice-live): keep the whole spoken request in delegations

- Author: **krj56** · Labels: P2, area/compression, tool/delegate, tool/tts, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165047 — [Feature]: Authenticated attachment admission and consent-controlled document processing

- Author: **Namsaraev** · Labels: P3, area/profiles, comp/agent, comp/gateway, comp/plugins, platform/telegram, tool/memory, type/security
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #165079 — Known-provider base_url skips /models probe; falls back to 256K even when endpoint metadata cache holds the correct window

- Author: **kkhanaaa** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #165090 — [Feature]: Raise or configure the four-job compression limit for concurrent sessions

- Author: **HouMinXi** · Labels: P3, area/compression, comp/agent, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165091 — [Feature]: Public validation before a built-in compression candidate commits

- Author: **HouMinXi** · Labels: P3, area/compression, comp/agent, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

---

To act on a packet, comment on this issue:

```
/packet <issue-number> approve      # send to plugin land
/packet <issue-number> stack        # apply the 40/8 + kernel stack first
/packet <issue-number> hold         # leave it for later
```

@c0wb0yp0tat0