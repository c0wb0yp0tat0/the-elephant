# Backlog watch — 2026-12-25T08:37:51Z

**8 change(s)** across 273 tracked items.

- [#176191](https://github.com/NousResearch/hermes-agent/issues/176191) new in scope: Agent finished hundreds of tasks while the one goal the user asked for stayed unmet
- [#176243](https://github.com/NousResearch/hermes-agent/issues/176243) new in scope: [Bug]: Hindsight live reminders appear inside the web_search untrusted result boundary
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) new in scope: [Bug]: Two /compress in a row send the user's last request to the model twice (`_ensure_compressed_has_user_turn` does not recognise a request that carries the summary)
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) issue labeled — **argus-nous[bot]** 
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) issue labeled — **argus-nous[bot]** 
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) issue labeled — **argus-nous[bot]** 
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) issue labeled — **argus-nous[bot]** 
- [#176268](https://github.com/NousResearch/hermes-agent/issues/176268) comment created — **tejasghalsasi** Reproduced on main 643094c0d33a. I ran your repro as a temporary pytest file against the checkout: `BEFORE 1 OUTCOME inserted AFTER 2 ['user', 'assistant', 'tool', 'user', 'assistant', 'tool']`. Your reading of main is still accurate at thi

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `606175b77d2b3a37…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0