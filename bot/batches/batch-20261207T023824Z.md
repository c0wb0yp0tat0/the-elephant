# Conversion batch — 2026-12-07T02:38:24Z

**203 packet(s)** prepared for human review. No credit taken: each packet names its author.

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

## #156817 — feat(delegation): opt-in read-only memory lookups for subagents (delegation.memory_read)

- Author: **DanielGuru** · Labels: P3, area/config, comp/agent, comp/cli, comp/plugins, comp/tools, tool/delegate, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #156928 — feat(memory): let a profile grow its bare-acknowledgement prefetch gate

- Author: **mpperez3** · Labels: P3, area/profiles, comp/agent, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #156997 — Webapp/Desktop: cross-surface messages render raw [Image attached at: …] + <memory-context> text instead of rich content

- Author: **miguelarios** · Labels: P2, area/webapp, comp/dashboard, comp/desktop, desktop/chat, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157035 — fix(memory): reset, dashboard reset and backup restore no longer race memory saves (salvage #140052, #135901)

- Author: **teknium1** · Labels: P3, ci-reviewed, comp/cli, comp/dashboard, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157065 — [Feature]: default memory write style to compact machine-readable notation (lossless encoding of facts)

- Author: **xitihangto** · Labels: P3, area/compression, comp/agent, tool/memory, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157146 — [Bug]: core_lock_upgrades() forces a -P pin over plugin upper bounds — downward caps can never be admitted (v0.23.2, regression from 950c35d0ef4)

- Author: **apedance** · Labels: P2, area/install-update, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157197 — [Bug]: Memory Keeper / Memory Palace only count tools whose names contain "memory": memory-provider tools score by naming accident

- Author: **hharkins** · Labels: P2, comp/dashboard, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157349 — Background review is always armed with skill_manage; no config key narrows its write surface

- Author: **devtroniu** · Labels: P3, area/config, comp/agent, tool/memory, tool/skills, type/security
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: yes · Repro: yes · Patch hint: yes
- **Recommendation: needs stack work first**

## #157351 — feat(background-review): the review writes only the surfaces the deployment declares

- Author: **devtroniu** · Labels: P3, area/config, tool/memory, tool/skills, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157418 — fix(achievements): count memory-provider tool calls by ownership

- Author: **Sahil-SS9** · Labels: P2, comp/agent, comp/plugins, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157607 — fix(memory): hoist a uniform nested target to the top level

- Author: **PennybagsCX** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157700 — fix(memory): accept derived grounding words in the query rewrite gate

- Author: **wufeng3689-star** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157909 — [Bug]: memory tool raises AttributeError on a non-dict element in operations, and reports it as an API-call failure

- Author: **ffpcs** · Labels: P3, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #157924 — [Bug]: honcho_search returns empty for content that exists — an empty result is not treated as a failure, so the peer-scoped fallback never runs

- Author: **olivergross** · Labels: P2, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157950 — feat(plugins): add pre/post_background_review and pre_curator_run lifecycle hooks

- Author: **tsella** · Labels: P3, comp/agent, comp/cli, comp/plugins, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157953 — fix(gateway): build a local session's agent in the session's workspace

- Author: **cbmd** · Labels: P2, comp/gateway, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #157967 — fix(memory): reject non-dict batch ops with a validation error, not AttributeError

- Author: **ArdaTkn** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #158302 — Update the OpenViking plugin catalog pin from 2.1.2 to 2.1.6

- Author: **i0ivi0i** · Labels: P2, area/install-update, cause/upstream, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158425 — plugin-catalog: add skill-review

- Author: **hosakb** · Labels: P3, area/profiles, comp/plugins, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158426 — [Feature]: Public API for the write-approval queue (Desktop review plugin)

- Author: **hosakb** · Labels: P3, area/profiles, comp/tools, tool/memory, type/feature
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158456 — Gateway: evicting the agent after a provider fallback never releases it (memory provider writer threads accumulate)

- Author: **DmytroVolodymyrson** · Labels: P2, comp/gateway, tool/memory, type/perf
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158468 — feat(memory): add `hermes memory dream`, consolidation across conversations

- Author: **pepeudue478-cpu** · Labels: P3, area/config, comp/cli, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158550 — feat(write-approval): one decision path and a public review API for staged writes

- Author: **weeix** · Labels: P2, comp/cli, comp/tools, tool/memory, tool/skills, type/feature
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158655 — hermes chat --oneshot (and piped/non-TTY -q) drops queued memory-provider writes on exit

- Author: **rubyrayjuntos** · Labels: P2, comp/cli, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #158680 — Memory write approval reports success when pending request persistence fails

- Author: **ismaelster** · Labels: P2, comp/tools, tool/file, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #158766 — memory(retaindb): skip ingest for incognito and burned sessions

- Author: **spwarty** · Labels: P3, comp/plugins, tool/memory, type/security
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #158921 — [Feature]: let OpenViking memory peers be scoped per person instead of per channel (peer_scope / peer_aliases)

- Author: **anya-agent** · Labels: P2, area/config, comp/plugins, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158953 — fix(write-approval): report a pending write that could not be saved as a failure

- Author: **ree2507** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #158957 — fix(review): keep remedies and project facts out of MEMORY.md; add store budget awareness

- Author: **XiaoZAZA** · Labels: P2, area/compression, comp/agent, tool/memory, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #159081 — fix(worker): warm native imports before the first turn thread starts

- Author: **ziruizhuang** · Labels: P2, os/windows, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159094 — gateway: typed dm/group chat scope — group turns never touch DM memory

- Author: **yqecea** · Labels: P3, area/sessions, comp/agent, comp/gateway, comp/plugins, platform/telegram, platform/whatsapp, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159204 — fix(memory): make recalled context advisory

- Author: **petertaras** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159435 — feat(webhook): per-route external memory provider mode (off|tools|full)

- Author: **nkissick-del** · Labels: P3, area/config, comp/gateway, platform/webhook, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159465 — memory: make the external prefetch timeout configurable

- Author: **bpawnzZ** · Labels: P2, area/config, comp/agent, comp/cli, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159474 — feat(mcp-catalog): add forever-brain optional MCP server (v0.1.1)

- Author: **NextArkDAO** · Labels: P3, tool/mcp, tool/memory, tool/skills
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159692 — Add Teresis to the community memory plugin catalog

- Author: **raitoxlol** · Labels: P3, area/profiles, comp/plugins, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159737 — Compaction rebuild refreshes memory and skills blocks inside the cached system prompt, restarting the provider prompt cache

- Author: **100yenadmin** · Labels: P2, area/compression, comp/agent, tool/memory, tool/skills, type/perf
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #159804 — Question: Honcho memory with several profiles, no messaging gateway, on Windows

- Author: **vladimirkovachev-cloud** · Labels: P3, area/profiles, area/sessions, comp/plugins, os/windows, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #159920 — BUG: memory zero-match feedback never crosses stores — wrong-target patches retry blind into the 'Memory consolidation failed' cap

- Author: **RandyZ** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #159937 — fix(memory): zero-match feedback names the sibling store; retry cap stops calling match failures "consolidation"

- Author: **RandyZ** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160035 — Gateway ACP sessions: memory providers never receive the session cwd (per-directory memory scope ignored)

- Author: **rfaleixo** · Labels: P2, comp/agent, comp/gateway, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160056 — Post-update pm generation can lack plugin dependency layers; running gateway never re-activates generations → memory provider silently unavailable for days

- Author: **paq85** · Labels: P2, comp/gateway, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160097 — fix(agent): pass the gateway session cwd to memory providers

- Author: **erywim** · Labels: P2, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160124 — Public per-turn scope for plugins (owner vs guest, reader audience)

- Author: **chefboyrdave21** · Labels: P2, comp/agent, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160295 — fix(agent): evaluate memory review nudge at turn finalization and reset counters after spawn

- Author: **pixelieee** · Labels: P2, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160625 — feat(plugins): add EverOS to plugin catalog

- Author: **cyfyifanchen** · Labels: P3, area/profiles, comp/plugins, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160659 — perf(memory): memoize provider-dir detection on the module signature

- Author: **TINKOUBUN** · Labels: P2, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160675 — [Bug]: A disabled MCP server named like a built-in toolset (e.g. `memory`) strips that toolset from every local/Desktop session

- Author: **Ne0teric** · Labels: P2, comp/gateway, tool/mcp, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160689 — fix(gateway): keep built-in toolsets that share an MCP server key

- Author: **cestercian** · Labels: P2, comp/gateway, tool/mcp, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160773 — feat(managed-worker): opt-in background review for managed workers

- Author: **NikolaRHristov** · Labels: P3, area/config, comp/agent, comp/cli, comp/gateway, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160867 — Approve staged skill and memory writes during live voice conversations

- Author: **kvnloo** · Labels: P3, comp/tools, tool/memory, tool/skills, tool/tts, type/feature
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160869 — [Feature]: Approve staged skill/memory writes without leaving the conversation (CLI subcommand + in-turn owner prompt)

- Author: **kvnloo** · Labels: P3, comp/cli, tool/memory, tool/skills, tool/terminal, tool/tts, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #160876 — A turned-off MCP server named like a built-in no longer hides that built-in tool, e.g. memory (#160675, salvage #160689)

- Author: **teknium1** · Labels: P2, tool/mcp, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160945 — [Bug]: cron agent sessions never get the external memory provider's tools (honcho_*), although the provider registers and activates

- Author: **47bluecloud** · Labels: P2, area/config, comp/agent, comp/plugins, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #160957 — Structured improvement memory for harness edits — predicted-versus-observed outcomes under a stable root cause

- Author: **Schlitzohr101** · Labels: P3, comp/agent, tool/memory, tool/skills, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161163 — /memory pending lists staged memory writes, but /memory approve|reject <id> report 'No pending memory write with id' for every listed id

- Author: **mjzappzz** · Labels: P2, comp/agent, comp/tools, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161218 — fix(mem0): gateway JSON origin envelope and empty/cron turns are stored as memory facts

- Author: **ramoblaze** · Labels: P3, comp/plugins, platform/discord, tool/code-exec, tool/file, tool/memory, type/bug
- Fix shape: file tooling (tools/file_* family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #161287 — hindsight provider: mirrored built-in memory writes never retire the rows they supersede

- Author: **fabioluissilva** · Labels: P2, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161345 — fix(gateway): /bg lane — delegation route, skip one-off review, footer fields, ledgered final sends

- Author: **TaoMasterCoder** · Labels: P2, area/config, area/streaming, tool/delegate, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #161520 — [Bug]: Multiplexed secondary profiles run with the built-in factory identity - SOUL.md, memory and platform_hints never reach the prompt

- Author: **lishun19960905-cmyk** · Labels: P2, area/profiles, comp/agent, comp/gateway, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161553 — Memory hooks refused for the default profile when multiplex_profiles is on (memory_caller_profile_unresolved)

- Author: **luizguimaraes** · Labels: P2, area/profiles, comp/agent, tool/memory, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161588 — fix(backup): include memories/ in quick state snapshots

- Author: **TakeshiTGAL** · Labels: P2, comp/cli, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #161959 — [Bug]: PM dependency discovery ignores managed memory.provider, syncs drop provider deps

- Author: **smiggiddy** · Labels: P2, area/config, comp/plugins, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #161997 — [background review] A lesson aimed at a locked skill is never shown: the fork is told to put it in a reply that is not published

- Author: **benperry6** · Labels: P2, comp/agent, tool/memory, tool/skills, type/bug
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162004 — fix(pm): honor managed config overlay in plugin dependency discovery

- Author: **SomSamantray** · Labels: P2, area/config, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162011 — [Bug]: Desktop stops showing a turn after a compression folds away the just-delivered reply; final reply never appears

- Author: **HanifCarroll** · Labels: P2, area/compression, area/sessions, comp/desktop, desktop/chat, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162015 — hermes-lcm: lcm.db corrupted 3x in 3 weeks — page 1 overwritten to offset 0 right after compaction bursts

- Author: **lx2059** · Labels: P2, area/compression, comp/plugins, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162026 — fix(desktop): no false no-reply notice after a long in-turn compaction

- Author: **manuelanguitatrejo** · Labels: P2, area/compression, area/sessions, area/streaming, comp/agent, comp/desktop, desktop/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162035 — THE READ GAP — a safety defect in the memory store

- Author: **c0wb0yp0tat0** · Labels: P3, area/compression, comp/agent, tool/memory, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162082 — fix(persistence/sqlite): walk the dedupe lineage with indexed single-table lookups

- Author: **mijanx** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162109 — Gateway: replies sent while a turn is running lose the [Replying to] pointer (follow-up to #101866)

- Author: **benperry6** · Labels: P2, area/compression, comp/gateway, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162208 — fix(aux): compression and titles on a Claude subscription custom route stay on the subscription (salvage #135091)

- Author: **teknium1** · Labels: P2, area/auth, area/billing, area/compression, ci-reviewed, comp/agent, provider/anthropic, type/bug
- Fix shape: auth/credential handling (auth.json, provider adapters)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #162237 — fix(memory): keep the last persisted entries when a write fails

- Author: **Shy7777** · Labels: P2, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162372 — fix(compression): keep a bot-delegation task as the in-flight task across compaction

- Author: **yuchengpersonal** · Labels: P2, area/compression, area/sessions, tool/delegate, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162373 — feat: adaptive performance-aware context compression for local inference

- Author: **DamianAlexanderPN** · Labels: P3, area/compression, area/local-models, provider/ollama, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162409 — chore(catalog): update Model Router to v0.20.3

- Author: **metamindedu** · Labels: P3, area/compression, comp/plugins, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162411 — fix(gateway): a mid-turn reply keeps the message it quotes

- Author: **benperry6** · Labels: P2, area/compression, comp/agent, comp/gateway, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162418 — fix: report unfinished todos on iteration exhaustion

- Author: **Priyeshshrivastav** · Labels: P2, area/compression
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162478 — feat(agent): add configurable compression.summary_instructions

- Author: **vKongv** · Labels: P3, area/compression, area/config, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162479 — Expose trusted per-span provenance for compaction carriers in session.transcript

- Author: **mwatz122** · Labels: P3, area/compression, area/sessions, comp/gateway, comp/tui-gateway, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162510 — [Bug]: Mid-turn compaction can end the transcript on a reinserted old reply (HTTP 400 prefill on Anthropic)

- Author: **asendotsinski** · Labels: P2, area/compression, comp/agent, provider/anthropic, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162530 — fix(gateway): session.history keeps the rows an in-place compaction archived

- Author: **enzo-adami** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162551 — [Bug]: The incoming user message has no `message_uid` when turn-start compaction and `pre_llm_call` run

- Author: **100yenadmin** · Labels: P2, area/compression, area/sessions, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162552 — fix(agent): the incoming user message carries its message_uid before the first flush

- Author: **100yenadmin** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162555 — fix(agent): preserve pending notifications across pre-API compaction

- Author: **nickfast2025** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162599 — fix(gateway): count post-reply reviews and orphaned API workers as in-flight work

- Author: **Mengchee118** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162624 — Erasing a message should also rebuild the compression summary that absorbed it

- Author: **VincentPorquet777** · Labels: P3, area/compression, comp/agent, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162627 — docs: add NeoCore to Memory Providers

- Author: **VincentPorquet777** · Labels: P3, tool/memory, type/docs
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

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

## #162700 — fix(compression): dedupe re-inserted tool calls in the typed summary input

- Author: **crayfish-ai** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162701 — Compaction stores consecutive notice rows (hidden / internal_notification) as one plain user row: display_kind lost, notices shown as one bubble

- Author: **sugukaga** · Labels: P2, area/compression, area/sessions, comp/gateway, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162707 — fix(compression): never leave the reinserted reply as the transcript tail

- Author: **pxpy** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162718 — Deterministic subagent holding: target resolution + session work-state ledger

- Author: **Adipat2003** · Labels: P2, area/compression, area/sessions, tool/delegate, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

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

## #162853 — fix(compression): a gateway turn leaves idle compaction to the background run

- Author: **ZK-Snarky** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162879 — [Bug]: Desktop shows the text-mode vision note as part of the user's message after reloading a session

- Author: **pxwelder** · Labels: P2, area/compression, area/sessions, comp/gateway, comp/tui-gateway, tool/vision, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162887 — fix(state): compaction copies keep their time by message_uid

- Author: **ZK-Snarky** · Labels: P2, area/compression, area/sessions, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162910 — feat: cut agent input — format-aware summaries, configurable result budgets, sectioned skills, read_file map/window

- Author: **NikolayGusev-astra** · Labels: P3, area/compression, area/config, tool/file, tool/skills, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162928 — [Bug]: Rotating compaction: the lineage transcript read sends pruned tool-result copies and the todo-appended user copy next to their originals

- Author: **adrione** · Labels: P2, area/compression, area/sessions, comp/gateway, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162934 — @-reference hard limit ignores the compression threshold: an accepted injection can be incompressible and force a compaction loop into session_reset

- Author: **Th0m45k** · Labels: P3, area/compression, area/sessions, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #162966 — test(plugins): conformance suites for platform, memory and context-engine plugin kinds

- Author: **unsupportedpastels** · Labels: P3, tool/memory, type/test
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #162999 — Compaction: keep the agent's own prose verbatim so decided plans survive (opt-in context engine + continuity eval)

- Author: **teknium1** · Labels: P3, area/compression, comp/agent, from-harness-scout, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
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

## #163104 — /v1/runs: answer a single-line /compress with the session's native compress mutation

- Author: **enckequity** · Labels: P3, area/compression, area/sessions, comp/gateway, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163162 — Compaction summary is injected as a user-role turn and rendered as "You:" — phantom user messages stall or misdirect the agent

- Author: **lease-logic** · Labels: P2, area/compression, area/sessions, comp/agent, tool/file, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163205 — fix(compaction): prevent turn-start cold prune from re-flushing resumed history

- Author: **yehsi2000** · Labels: P2, area/compression, area/sessions, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163212 — [Feature]: Plugin hooks needed to package a local-model integration as a plugin

- Author: **recoilburner** · Labels: P2, area/compression, area/local-models, area/webapp, comp/gateway, comp/plugins, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163262 — fix(compaction): never emit two consecutive visible turns at the handoff

- Author: **mangyan1** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163313 — fix(gateway): a local chat's idle compaction follows the profile's current config

- Author: **AlejandroAkbal** · Labels: P2, area/compression, area/config, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163435 — fix(state): rebuild legacy messages tables without a PRIMARY KEY on id (int(None) compaction crash, #143402)

- Author: **ysun0804** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163470 — fix(cli): honor context override before first turn

- Author: **Allinaent** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163479 — feat(cron,gateway): profile_context opt-out for cron jobs and webhook routes

- Author: **0xthomass** · Labels: P3, platform/webhook, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163488 — feat(adaptive-compression): cache-aware prefill/decode signals, stable prefix and shared-backend resource manager (stacked on #162373)

- Author: **DamianAlexanderPN** · Labels: P3, area/compression, area/config, area/local-models, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163512 — Desktop: a history window cannot continue a turn longer than 120 rows on a rotated session lineage

- Author: **BearHuddleston** · Labels: P2, area/compression, area/sessions, area/webapp, comp/desktop, desktop/chat, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163515 — [Bug]: Desktop — merged compaction carrier re-appends old assistant text after the final reply

- Author: **CCXXXI** · Labels: P2, area/compression, area/sessions, comp/cli, tool/file, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163517 — `hermes plugins show` reports "not enabled" for bundled / model-provider / active memory-provider plugins that `plugins list` reports as enabled

- Author: **yusten6eo** · Labels: P2, comp/cli, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163542 — Repeated in-turn compaction has no convergence guard: a turn can compact forever without answering

- Author: **wujinkim** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163544 — fix(agent): attach a convergence directive when a turn compacts repeatedly

- Author: **wujinkim** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163659 — feat(kanban): compact kanban_show for status reads; lifecycle refusals say where the card is

- Author: **RichardHojunJang** · Labels: P3, area/compression, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163662 — [Bug]: Route-scoped prompt cap from an aggregator is adopted as the model's context window and persisted — session silently shrinks 1M→100K, then auto-resets

- Author: **Heybinshao** · Labels: P2, area/compression, area/sessions, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163706 — [Bug]: Structural no-op backoff stays armed mid-turn and lets oversized CJK tool loops bypass compression

- Author: **quietorbyte** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163712 — Cron output delivered into Bot Chat reaches memory providers as the user's own message

- Author: **domenicomassafra** · Labels: P2, comp/cron, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163713 — fix(compression): treat pool_saturated admission refusal as a transient defer

- Author: **carlotestor** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163780 — [Bug]: Codex app-server retains stale thread_id binding after terminal contextWindowExceeded failure

- Author: **quietorbyte** · Labels: P2, area/compression, area/sessions, comp/agent, provider/openai, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163788 — [Bug]: Background idle compaction stays disabled for existing local sessions after enabling global policy

- Author: **domenicomassafra** · Labels: P2, area/compression, area/config, area/sessions, comp/gateway, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163824 — [Feature]: post-build (memory-provider / context-engine) tools should follow the default deferral policy, and ignored `defer` names should warn

- Author: **sterman** · Labels: P3, area/config, comp/agent, comp/tools, tool/memory, type/feature
- Fix shape: agent loop / tool execution (agent/*)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163834 — Custom endpoint ignores the exact models.dev entry it already has on disk: qwen4-max resolves to the bare "qwen" catch-all (131,072 instead of 1,000,000)

- Author: **XiLeePapa** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163835 — Custom-endpoint editor cannot clear a stored context_length: blank and explicit null are both no-ops, so an invalid value (1 → below the 64K floor) is permanent from the UI

- Author: **XiLeePapa** · Labels: P2, area/compression, area/config, comp/cli, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163836 — OpenCode Go sessions over the 48 MiB request cap compress and retry instead of failing every turn (port pi#12700)

- Author: **teknium1** · Labels: P2, area/compression, provider/other, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163847 — feat(agent): add delegated-loop runtime registry, capability hook, and identity-safe provider unregistration

- Author: **alexderz** · Labels: P3, area/compression, area/profiles, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163929 — [Feature]: Pass an explicit turn_origin to memory providers

- Author: **raitoxlol** · Labels: P3, area/compression, comp/agent, comp/plugins, tool/memory, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163962 — fix(agent): thread runtime reasoning rejections into the stale-thinking wire predicate

- Author: **luperrypf** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163964 — Compression summaries switch to another language (e.g. Russian) in English sessions; add compression.summary_language

- Author: **Thehexxfx** · Labels: P2, area/compression, area/config, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163966 — context.engine: <name> silently degrades to the built-in compressor when the engine module has a long docstring (8 KB discovery sniff)

- Author: **cainzjuss-cmd** · Labels: P2, area/compression, comp/plugins, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163967 — fix(plugins): discovery sniffs the whole module, so a documented engine is not skipped

- Author: **cainzjuss-cmd** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #163982 — [Bug]: llm_request middleware runs after the reasoning echo pad, so a message-rewriting plugin drops reasoning_content and DeepSeek thinking mode 400s

- Author: **GopherXZG** · Labels: P2, area/compression, comp/agent, provider/deepseek, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #163995 — [Bug]: Auto-reset/compression continuation session does not inherit the parent's user-set title — it gets re-titled by the LLM

- Author: **Freakwill** · Labels: P2, area/compression, area/sessions, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164017 — feat(catalog): add projects-hub

- Author: **Efendiminati** · Labels: P3, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164036 — fix(models): size Amazon Ergo from its card and keep Grok 4.7 in the frontier tier

- Author: **jaypea** · Labels: P2, area/compression, provider/bedrock, provider/xai
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164041 — [Bug]: context compression summarizes `<untrusted_tool_result>`-wrapped tool results as raw text (failure marker lost, wrapper text leaks into the fallback summary)

- Author: **agalanv1** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164072 — fix(context): scope local served windows across switches and fallback

- Author: **JuanTS** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164106 — Tracking: storage-area PR reviews and bug triage (Dec 2026)

- Author: **yoniebans** · Labels: P2, area/compression, area/profiles, area/sessions, comp/gateway, os/windows
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164124 — Context compression: a content-policy-blocked summary should retry on the configured aux fallback chain, not silently degrade

- Author: **monerostar** · Labels: P3, area/compression, comp/agent, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164129 — fix(agent): re-evaluate compression backoff as tool history grows

- Author: **TSk615** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164161 — fix(memory): mirror background-review memory writes to external providers

- Author: **GJMcClintock** · Labels: P2, tool/memory, type/bug
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164199 — [Bug]: Gemini native privacy & auth hygiene gaps — `GenerateContent` omits request-level `store: false`, `Interactions` long-decode forces `store: true` on hop 1, and `last_auth_error.message` persists unredacted strings

- Author: **xngg1021** · Labels: P3, area/auth, area/compression, comp/agent, provider/gemini, type/security
- Fix shape: auth/credential handling (auth.json, provider adapters)
- Stack-heavy: yes · Repro: no · Patch hint: yes
- **Recommendation: needs stack work first**

## #164202 — [Bug]: max-iterations nudge is quoted as the user's own words by compaction, and the compressor has two predicates that disagree about it

- Author: **Heybinshao** · Labels: P2, area/compression, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #164261 — [Feature]: Supported graceful local Gateway shutdown from a Desktop plugin

- Author: **rumugius** · Labels: P3, comp/gateway, comp/tui-gateway, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164291 — fix(agent): a below-floor context window is not a long conversation

- Author: **kassemfor** · Labels: P2, area/compression, area/local-models, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #164319 — Compaction summaries keep each shell command and its exit code

- Author: **teknium1** · Labels: P3, area/compression, tool/terminal, type/feature
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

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

## #164608 — plugin-catalog: holographic 0.41.0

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

## #165152 — fix(plugin-catalog): re-pin Severian to v0.6.7

- Author: **Sahil-SS9** · Labels: P3, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165180 — [Feature]: Public config schema API for memory provider plugins

- Author: **manthis** · Labels: P2, area/config, comp/cli, comp/plugins, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165183 — fix(gateway): reserve the omission marker in the Discussion prompt budget

- Author: **enkae-code** · Labels: P2, area/compression, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165219 — feat(memory): scope local approval targets independently

- Author: **DigitalSteel** · Labels: P3, area/config, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #165220 — plugin-catalog: add Neighbor for Hermes

- Author: **cygnostik** · Labels: P3, tool/memory
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165229 — sync_status shows stale 'local_events' count after successful push

- Author: **MuddyPaws2** · Labels: P3, comp/tools, tool/memory, type/bug
- Fix shape: tool surface (tools/*)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #165237 — Local endpoint probe-down falls through to hardcoded catalog ('qwen' → 131072) with INFO-only logging — sessions compress at ~105k despite a 512K server

- Author: **jacklxc** · Labels: P2, area/compression, area/local-models, comp/agent, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #165244 — plugin-catalog: add quiet-review

- Author: **rainman74** · Labels: P3, tool/memory, type/feature
- Fix shape: memory read/write path (tools/memory_tool_store.py family)
- Stack-heavy: no · Repro: no · Patch hint: yes
- **Recommendation: human read required**

## #165251 — [Bug]: kanban stop-guard false protocol_violation after context compression prunes the terminal handoff call

- Author: **SvenWandgrimeurs** · Labels: P2, area/compression, area/sessions, comp/agent, tool/file, type/bug
- Fix shape: compaction/summary path (agent/context_compressor family)
- Stack-heavy: no · Repro: yes · Patch hint: yes
- **Recommendation: plugin land**

## #165277 — [Bug]: Compaction silently truncates summaries that quote the end marker

- Author: **mediaogre** · Labels: P2, area/compression, comp/agent, type/bug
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