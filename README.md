# the-elephant

A standalone, host-free engine for gated, provenance-backed agent operations —
currently powering a human-gated backlog-triage loop for `NousResearch/hermes-agent`
(issue #54572's wrong-region patch guard as its first converted plugin).

## Layout (three isolated refs)

- **`main`** — the engine: pure-stdlib cores, thin adapters, tests, workflows, scoped byte-pins.
  Review and CI are project policy. Only repository settings can enforce them.
  `.github/main-rules.json` is an unapplied proposal for a merge-commit workflow.
  A maintainer must verify check names and queue topology before enabling it.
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
- `sh kernel/run.sh` — byte-pin manifest generator; it does not rebuild or delete ledgers.
- `sh kernel/historical.sh NEW_OUTPUT_DIR` — legacy historical reconstruction in a new,
  isolated directory. It uses the legacy local inputs, not an immutable ops-state
  snapshot; its output requires independent verification and can be incomplete.

## Gates

- `tests.yml` runs the portable core and pinned host on three OSes. The complete bot
  suite runs on Linux/Python 3.12. Site shell tests need Bash 4+ on PATH.
- `pin-check.yml` compares the manifest, receipt hashes, Git blobs and checkout bytes.
- `merge-receipt.yml` checks exported pairs at `kernel/ledger-ref.txt` and replays
  changed cases in separate Docker containers with networking disabled. Both
  passes run as the runner UID with no added privileges. Isolation failures stop the job.
  PRs need the actual two-parent merge. The recut push builds a local rehearsal
  against `1ea30bf`; it cannot stand in for a PR merge. A group without a single
  matching base and candidate needs separate review. The unchanged warning-only
  instrument policy is not a fixed case. The jobs cover PRs, merge groups and
  pushes to main or the named rehearsal branch.
- The scope is the checked tree. Archived PR refs can outlive branches, including
  `refs/pull/2/head` (`d4eec043`) in the upstream repository. Only the repository
  owner can decide whether to request removal from GitHub.
- Human-gate commands on the batch/watch issues: `/packet <issue> approve|stack|hold`,
  `/approve <issue> [comment]`. Scheduled CI processes only repo-local packets; upstream
  approvals run separately on the rig, with durability limits documented in `bot/README.md`.

## Verify

```bash
python3 -m pytest proto conversions/54572-fuzzy-guard bot -q
```
