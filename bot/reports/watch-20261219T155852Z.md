# Backlog watch — 2026-12-19T15:58:52Z

**9 change(s)** across 209 tracked items.

- [#173133](https://github.com/NousResearch/hermes-agent/issues/173133) new in scope: [Feature]: Cache-aware validated checkpoints for long-lived sessions
- [#173144](https://github.com/NousResearch/hermes-agent/issues/173144) new in scope: Desktop chat shows duplicated messages after context compaction (reload renders correctly)
- [#164830](https://github.com/NousResearch/hermes-agent/issues/164830) comments 3→4 — **leyhux101-bit**: A use case this PR gets close to but, as far as I can tell from the description, does not fully cover: **long single-turn runs with a hook-injected policy text**.

**Setup.** We inject a short, fixed rules text (about 3.7k chars) through a 
- [#164830](https://github.com/NousResearch/hermes-agent/issues/164830) comment created — **leyhux101-bit** A use case this PR gets close to but, as far as I can tell from the description, does not fully cover: **long single-turn runs with a hook-injected policy text**.

**Setup.** We inject a short, fixed rules text (about 3.7k chars) through a 
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) labels ['P2', 'area/compression', 'area/config', 'comp/agent', 'type/perf'] → ['P2', 'area/compression', 'area/config', 'comp/agent', 'type/bug']
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) comments 1→3 — **lucapaderni-repo**: A data point for the moderate case that #172975 deliberately lets through. It doesn't cause a lockout, but it costs something on every compaction.

**Setup:** Hermes v1.0.6, main model `claude-opus-5-5` (1M window), `threshold_tokens: 22000
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) comment created — **lucapaderni-repo** A data point for the moderate case that #172975 deliberately lets through. It doesn't cause a lockout, but it costs something on every compaction.

**Setup:** Hermes v1.0.6, main model `claude-opus-5-5` (1M window), `threshold_tokens: 22000
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) issue labeled — **argus-nous[bot]** 
- [#170975](https://github.com/NousResearch/hermes-agent/issues/170975) issue unlabeled — **argus-nous[bot]** 

## Rig receipts

- `proto` exit=0 — 33 passed in 0.09s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `f1a0b729fc4f90e4…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0