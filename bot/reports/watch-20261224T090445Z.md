# Backlog watch — 2026-12-24T09:04:45Z

**9 change(s)** across 263 tracked items.

- [#175569](https://github.com/NousResearch/hermes-agent/issues/175569) new in scope: [Feature] Per-message attribution end-to-end: persist it, surface it, forward it to hooks
- [#175598](https://github.com/NousResearch/hermes-agent/issues/175598) new in scope: [Bug]: Desktop shows 900K instead of the saved 872K window for an idle Codex chat
- [#175623](https://github.com/NousResearch/hermes-agent/issues/175623) new in scope: [Bug]: model metadata /v1/models probe honors the macOS system proxy — loopback 127.0.0.1 answered 502 by the proxy, context window falls back to 256K
- [#175638](https://github.com/NousResearch/hermes-agent/issues/175638) new in scope: [Bug]: admission owner payload readers leak JSONDecodeError on corrupt session_admissions.payload_json
- [#175651](https://github.com/NousResearch/hermes-agent/issues/175651) new in scope: Emoji reactions persist but never surface: model annotation never fires; UI drops them on compacted/duplicated messages
- [#164202](https://github.com/NousResearch/hermes-agent/issues/164202) state open → closed
- [#164202](https://github.com/NousResearch/hermes-agent/issues/164202) updated 2026-12-24T08:51:09Z
- [#164202](https://github.com/NousResearch/hermes-agent/issues/164202) issue closed — **kshitijk4poor** 
- [#175638](https://github.com/NousResearch/hermes-agent/issues/175638) comment created — **tejasghalsasi** A fix is ready on a branch: https://github.com/tejasghalsasi/hermes-agent/tree/fix/admission-owner-corrupt-payload-skip (a PR goes up as soon as a PR slot frees; the account holds the 5-open-PR cap).

persistence/sqlite/authority/_admission

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `dfae134774d5796a…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0