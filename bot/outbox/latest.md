# Backlog watch — 2026-12-18T11:46:36Z

**6 change(s)** across 193 tracked items.

- [#172307](https://github.com/NousResearch/hermes-agent/issues/172307) new in scope: [Bug][Mobile Android] Memory Provider settings sheet: "No MemoryProvidersConfigResponse variant matched" — declared surface sends boolean value for an unset bool field
- [#172337](https://github.com/NousResearch/hermes-agent/issues/172337) new in scope: [Bug]: Desktop Bot Chat: after context compression the tab caption degrades and /new stops rerouting to /compact (canonical_session id drifts off the lineage root)
- [#172339](https://github.com/NousResearch/hermes-agent/issues/172339) new in scope: [Bug]:Stale legacy custom_providers row shadows the keyed provider — Desktop context edits appear to revert; `config migrate` does not merge duplicates
- [#172366](https://github.com/NousResearch/hermes-agent/issues/172366) new in scope: [Bug]: Catalog update can leave an active memory plugin without its first Node runtime dependency (OpenViking 3.0.2)
- [#172376](https://github.com/NousResearch/hermes-agent/issues/172376) new in scope: [Bug]: compression.checkpoint_required=true refuses manual /compress even when the memory provider implements checkpoint API v2 (auto compaction works)
- [#172411](https://github.com/NousResearch/hermes-agent/issues/172411) new in scope: [Bug][Mobile iOS] Internal messages appear as my own and earlier replies are hard to reach in long Desktop chats

## Rig receipts

- `proto` exit=0 — 33 passed in 0.06s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `fa7a3bb91d8afd1c…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0