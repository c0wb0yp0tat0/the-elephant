# the-elephant

A standalone, host-free engine for gated, provenance-backed agent operations —
currently powering a human-gated backlog-triage loop for `NousResearch/hermes-agent`
(issue #54572's wrong-region patch guard as its first converted plugin).

## Layout (three isolated refs)

- **`main`** — the engine: pure-stdlib cores, thin adapters, tests, workflows, scoped byte-pins.
  Code moves only via reviewed PRs + CI gates (`tests`, `pin-check`).
- **`ops-state`** — the unified triage ledger: bot state, digests, batch/decision records,
  site prose and history. The bot's write authority lives here; mutable data never touches `main`.
- **`gh-pages`** — transient CI deploy artifact: the site rendered from `ops-state`
  (0 committed `.html` on `main`).

## Engine inventory

- `proto/fams/` — host-free prototypes: failure-origin index (FTS5), pre-action guard,
  tombstones + derived revocation, concurrency primitives (generation CAS).
- `conversions/54572-fuzzy-guard/` — pure-stdlib core + thin adapter + plugin manifest
  (wrong-region fuzzy-match guard), kernel-processed (CEG/decisions valid).
- `bot/` — the triage loop: `backlog_watch.py` (ETag polling, human-gate digest),
  `batch_prep.py` (packet generation), `record_digest.py` (kernel receipts),
  `gate_post.py` (pre-post 40/8 + kernel gate for hand comments).
- `kernel/run.sh` — byte-pin manifest generator (L1–L3 code manifests only) + ARK validation.

## Gates

- `tests.yml` — proto + conversions + bot offline tests on every push/PR.
- `pin-check.yml` — `kernel/receipts.json` byte-pins vs `HEAD` on every push/PR.
- Human-gate commands on the batch/watch issues: `/packet <issue> approve|stack|hold`,
  `/approve <issue> [comment]` (consumed idempotently; `LEG_B=0` in CI keeps commands pending for the rig).

## Verify

```bash
python3 -m pytest proto conversions/54572-fuzzy-guard bot -q
```
