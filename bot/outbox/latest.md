# Backlog watch — 2026-12-06T09:08:53Z

**1 change(s)** across 60 tracked items.

- [#164919](https://github.com/NousResearch/hermes-agent/issues/164919) comments 0→1 — **jwatson1283**: ## Reproduced on `origin/main` — the report is accurate, and the cost is ~400× the bounded path

I built a lineage corpus through the real store API and measured the exact request Desktop sends. Short version: **the unbounded lineage read i

## Rig receipts

- `read-restore` exit=None — skipped (instrument not present on this host)
- `wasi-case-table` exit=None — skipped (instrument not present on this host)
- `proto` exit=0 — 17 passed, 1 skipped in 0.10s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `a78f7a46609fc6aa…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0