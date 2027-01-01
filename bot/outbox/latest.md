# Backlog watch — 2027-01-01T08:47:21Z

**6 change(s)** across 361 tracked items.

- [#181216](https://github.com/NousResearch/hermes-agent/issues/181216) new in scope: [Bug] Repeated lean fallback summaries retain the opening instruction but drop its later cancellation
- [#181219](https://github.com/NousResearch/hermes-agent/issues/181219) new in scope: [Bug] Static fallback produces identical handoffs for refused and successful terminal calls once 12 assistant rows fill Completed Actions
- [#181225](https://github.com/NousResearch/hermes-agent/issues/181225) new in scope: [Feature]: Keep a status visible while a background summary outlives the 10 s turn hold
- [#181276](https://github.com/NousResearch/hermes-agent/issues/181276) new in scope: [Bug] Compaction protects an old git skill when a user says “digital notes”
- [#181366](https://github.com/NousResearch/hermes-agent/issues/181366) new in scope: [Bug]: bound_model_input_without_hygiene drops the whole conversation when the last rows are one long tool loop (model answers from another chat's context)
- [#181382](https://github.com/NousResearch/hermes-agent/issues/181382) new in scope: Long agentic turns re-append the pending user message to model context on every intermediate tool round (store delivery layer verified clean)

## Rig receipts

- `proto` exit=0 — 33 passed in 0.09s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `f3363a7757f11453…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0