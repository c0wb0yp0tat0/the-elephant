# Backlog watch — 2026-12-22T10:35:33Z

**3 change(s)** across 239 tracked items.

- [#174427](https://github.com/NousResearch/hermes-agent/issues/174427) new in scope: RFC: Unified context-limit self-recovery contract across providers and inference engines
- [#174441](https://github.com/NousResearch/hermes-agent/issues/174441) new in scope: Feature request: system-prompt sections at an "after_identity" position, with a session start time
- [#174427](https://github.com/NousResearch/hermes-agent/issues/174427) comment created — **dashiming** ## Supplementary (part 3): archive-tier atomicity — absorbing @YichengQiao's review

Verified the boundary case against #174219 directly: `_archive_and_commit_prune` prices the post-archive transcript (pointers included) against the message

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `699ecc52ecdcaec3…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0