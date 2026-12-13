# Navigation — Failure-as-Memory + Governed State

**Strategy:** close the RFC small, harden the plugin route, and build the harness-neutral substrate for failure-origin memory and governed state. **Boundary:** the RFC closes on the RFC; the `3oltan-seo` pilot is separate; this repo is the strategy and stack. **Gate:** nothing posts publicly except on the pair's word.

## Start here

1. [index.html](index.html) — the rendered hub.
2. [STRATEGY.md](STRATEGY.md) — the strategy, tracks, success criteria, phases, owners, open rows.
3. [STACK.md](STACK.md) — DP1–DP5 lower-triangular cut, components, repo layout, interfaces, data model, verification stack.
4. [TRACK-B-KVNLOO.md](TRACK-B-KVNLOO.md) — the fold decision and DP-by-DP mapping onto kvnloo's `port/v0.1`.
5. [CHAIN-LESSONS.md](CHAIN-LESSONS.md) — the memory-chain lessons that change the build, with receipts.
6. [LIFECYCLE.md](LIFECYCLE.md) — the eight operators and the single cost account.
7. [bot/](bot/) — the human-gated backlog watchdog: ETag events, rig verification, kernel receipts, private issue inbox.
8. [proto/](proto/) — the DP1–DP3 dependency probe (test suite; see `verification/proto-tests.log`).
9. [RIG.md](RIG.md) — the evidence inventory: instruments run, historical records, honest limits.
10. [PLAN.md](PLAN.md) — execution order and immediate next actions.
11. [run-record.md](run-record.md) — the canonical 40/8 run + the 40/40 composition check.
12. [kernel/](kernel/) — historical [CEG validation](kernel/elephant-ceg-validation.json), [decision validation](kernel/elephant-decisions-validation.json), [exported digest pairs](bot/receipts/), [SHA-bound receipts](kernel/receipts.json), [run script](kernel/run.sh).

The [ARK edition checksum](archive/ark-3.1.0-edition-1.sha256.txt) pins the correction map for 23 pairs at `b34eed2`.
From the engine checkout run `python kernel/exports.py LEDGER` on this full Git worktree.
Add `--build-edition` to materialize the map and corrected pairs under `archive/` locally.
The previous receipt is available with `git show df63daf:kernel/receipts.json` in the ledger.

## The evidence pack

- [evidence/xngg-1204-strategy.md](evidence/xngg-1204-strategy.md) — the practical recommendation: close small, fresh harness-neutral repo.
- [evidence/xngg-1205-stack.md](evidence/xngg-1205-stack.md) — pin/patch stack, five catches, true harness-neutral layout, provenance.
- [evidence/xngg-axiomatic.md](evidence/xngg-axiomatic.md) — the lower-triangular DP1–DP5 cut.
- [evidence/xngg-finale-7442867660.md](evidence/xngg-finale-7442867660.md) — section 2: the elephant and the closing wish.
- [verification/](verification/) — live instrument logs, plugin tests/validation, E8 battery, WASI logs, kernel doctor, pin reverify, fleet/WASI records.

## The work product

- [analysis/spine-and-governance.md](analysis/spine-and-governance.md) — mechanisms 1–4, 6–14.
- [analysis/red-team.md](analysis/red-team.md) — red team, team mental models, psychological safety.
- [analysis/instruments-and-generation.md](analysis/instruments-and-generation.md) — 3-prong, run feedback, cold-held synthesis, discovery probe, mode-frame generation.
- [analysis/holds.md](analysis/holds.md) — the applied holds (26–40).
- [capture.md](capture.md) — source→artifact lineage.
- [workers/worker-1/artifact.md](workers/worker-1/artifact.md) + [summary.md](workers/worker-1/summary.md) — the dispatch-envelope artifact and summary.
- [validation.txt](validation.txt) — the run validator's PASS.

## Gate status

- Run validator: **PASS** (`validation.txt`).
- Kernel: CEG **valid**; decision ledger **valid**; receipts match.
- Cold-reader discovery probe: **PASS**.
- Renderer: **every document, zero broken links**.
- Public posting from this strategy run: **none** — the 2026-12-05 assembled reply is already live (`7441120986`); the short update is live (`7452932415`, 2026-12-06 06:22:24 UTC); the measured answer to the finale is staged and word-gated.