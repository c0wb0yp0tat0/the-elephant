# Backlog watch — 2026-12-23T09:40:48Z

**19 change(s)** across 249 tracked items.

- [#174994](https://github.com/NousResearch/hermes-agent/issues/174994) new in scope: [Bug]: /queue (/q) sent during /compress runs a full turn inline and blocks the entire Signal SSE reader
- [#175033](https://github.com/NousResearch/hermes-agent/issues/175033) new in scope: Desktop: reopening a long compacted chat silently drops its oldest messages
- [#175094](https://github.com/NousResearch/hermes-agent/issues/175094) new in scope: [Bug]: /review completion notice echoes the full conversation excerpt back into the parent chat
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) new in scope: [Master]: Unify and context-scale non-tool injection &amp; truncation caps, eliminate silent drops, and support massive-payload digestion
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) new in scope: [Bug]: Desktop transcript history breaks in long sessions (200+ tool/thinking rows per turn, repeated compactions)
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue opened — **100yenadmin** 
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue labeled — **argus-nous[bot]** 
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue labeled — **argus-nous[bot]** 
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue labeled — **argus-nous[bot]** 
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue labeled — **argus-nous[bot]** 
- [#175108](https://github.com/NousResearch/hermes-agent/issues/175108) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue opened — **swenhao** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) issue labeled — **argus-nous[bot]** 
- [#175109](https://github.com/NousResearch/hermes-agent/issues/175109) comment created — **whyyagswhy** Reproduced on `origin/main` `e4ff9836cc7c136ae3b430a0762396cff046e2f3` with a synthetic session built through the real `archive_and_compact` path (23 compactions, 200+ rows after the latest user prompt, 9,669 rows: 403 active, 9,220 compact

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `05866cd555d4d299…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0