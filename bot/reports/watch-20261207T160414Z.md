# Backlog watch — 2026-12-07T16:04:14Z

**3 change(s)** across 72 tracked items.

- [#165607](https://github.com/NousResearch/hermes-agent/issues/165607) new in scope: Context-length auto-detection fails behind llama-swap-style routers: bare /props 404s without a model param, so the llama.cpp probe never runs (256K fallback)
- [#165607](https://github.com/NousResearch/hermes-agent/issues/165607) issue opened — **macrint** 
- [#165047](https://github.com/NousResearch/hermes-agent/issues/165047) comments 2→3 — **Namsaraev**: One deployment clarification from an operator running Hermes with isolated execution profiles:

The Docker Compose bind mount discussed above describes the upstream **"Hermes itself running in Docker"** deployment. It should not be conflate

## Rig receipts

- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS
- `proto` exit=0 — 25 passed in 0.11s

## Verification card

- 40/8 composition: **40/40 fired** (`run-record.md`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `4a5b31b590a5d0a2…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0