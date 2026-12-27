# Backlog watch — 2026-12-27T20:51:55Z

**12 change(s)** across 300 tracked items.

- [#177374](https://github.com/NousResearch/hermes-agent/issues/177374) new in scope: [Bug]: ContextCompressor lacks cache-safe stale tool-result clearing before full 500K-token compaction on glm-5.4
- [#177442](https://github.com/NousResearch/hermes-agent/issues/177442) new in scope: [Desktop] Library indexes paths and links quoted in context-compaction summaries as artifacts
- [#177475](https://github.com/NousResearch/hermes-agent/issues/177475) new in scope: fix(agent): clamp max_tokens to context_length − prompt when a proxy injects the output reservation (400 "request exceeds the context window")
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) new in scope: [Bug]: a corrupt goal/loop/heartbeat state row leaks JSONDecodeError from worker compression publish instead of refusing cleanly
- [#175918](https://github.com/NousResearch/hermes-agent/issues/175918) comments 0→2 — **rodolphebertrand**: Repro data from a fresh occurrence on 2026-12-27 (Hermes v1.0.6, HEAD `4f198968`, 2026-12-24). Same terminal state as the report — overflow → recovery fails → auto-reset — but the intermediate mechanism is **not** the resume/breaker path tr
- [#175918](https://github.com/NousResearch/hermes-agent/issues/175918) comment created — **rodolphebertrand** Repro data from a fresh occurrence on 2026-12-27 (Hermes v1.0.6, HEAD `4f198968`, 2026-12-24). Same terminal state as the report — overflow → recovery fails → auto-reset — but the intermediate mechanism is **not** the resume/breaker path tr
- [#177475](https://github.com/NousResearch/hermes-agent/issues/177475) comment created — **YichengQiao** I tested the retry end to end with `hermes chat --oneshot` and a local streaming HTTP fixture that applies 32768 only when the client omits `max_tokens`. The fixture replays the reported 400, so this checks what Hermes actually sends withou
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) issue labeled — **argus-nous[bot]** 
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) issue labeled — **argus-nous[bot]** 
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) issue labeled — **argus-nous[bot]** 
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) issue unlabeled — **argus-nous[bot]** 
- [#177481](https://github.com/NousResearch/hermes-agent/issues/177481) comment created — **YichengQiao** I could reproduce the setup on current main (`3a5432c7`), but the publish now succeeds. #174158 replaced `_migrate_worker_automation` with [a migration that checks both sides of the rotation](https://github.com/NousResearch/hermes-agent/blo

## Rig receipts

- `proto` exit=0 — 33 passed in 0.07s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `c06cb23651a7e07c…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0