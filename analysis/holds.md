[← map](../NAVIGATION.md) · [strategy](../STRATEGY.md) · [stack](../STACK.md) · [rig](../RIG.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Applied holds — the strategy run

## 26. Poka-Yoke

- The lower-triangular import rule is enforced by an AST test, not a convention.
- Writes fail closed; `UNSCANNED_NOOP` is an explicit opt-in, never a silent default.
- Pre-registration blocks expectation edits after the fact; divergence is a finding.
- The stale mutant blocks a broken instrument: if it returns ALL PASS, the run is HARNESS-FAULT.
- The word gate blocks any public post; the private repo blocks accidental exposure.

## 27. Transactive Memory

| Knowledge | Route |
|---|---|
| Safety floor + seam | kvnloo's `core-seam/` patches; `xngg/store-zero-host-imports` `8a34765c` |
| Plugin route | `kvnloo/hermes-memory-chain` `port/v0.1`; `chain_core.py` + `hermes_adapter.py` |
| Axiomatic cut | xngg1021's `7381137630`; DP1–DP3 pure stdlib, DP4–DP5 thin wiring |
| Failure-origin ledger | kvnloo's `#115–#116`; pre-action enforcement (`#41963` lesson) |
| Kernel semantics | xngg1021's `academic-research-kernel` source + `audit-paper` skill |
| Field contour | 3oltan-seo; `9e45b168…`, `4fa0d60a…`, `3ff6aee4…` |
| Fleet/bench | seat-kit workflow, `SEAT-KIT.sh --verify`, `verification/wasi-bench-20261205.md` |
| Regression tracker | #143547, maintained voluntarily by dokterdok (community, not Nous) |
| The word | the pair (maintainer + a trusted reviewer) |

## 29. Pre-Mortem

- **The strategy stays doc-only** → the verification pack and the next probes are the mitigation; a missing receipt stops the line.
- **The core floor stalls upstream** → local pin + `git am`; the schedule decouples.
- **The plugin becomes a fork** → AST import tests + `validate_plugin_dir` + the atomic-write callback row.
- **The fresh repo becomes a second flat store** → indexed schema, keyed transitions, budgeted retrieval, and revocation are the acceptance criteria.
- **The corpus is unavailable** → stage from `~/.hermes/sessions/*.jsonl` with the scrubber; the metric stays next-turn recovery.
- **The Windows gaps widen** → named rows, never pooled; the claim is per-seat receipts.
- **The comment gets written first** → the word gate and the phase order are the control.

## 30. A3

- **Context:** the thread converged on a fresh harness-neutral substrate; the rig has the instruments and receipts.
- **Current condition:** four prior deliverables rejected; the strategy was comment-shaped.
- **Target condition:** a rig-grounded strategy + stack plan that passes the gates and survives the first probes.
- **Root cause:** generating before loading the thread's ingredients and the rig's records.
- **Countermeasure:** real-work-first + pre-registration + the verification pack + the surface boundary.
- **Follow-up:** score the pair's verdict and the first probe outcomes against the calibration ledger.

## 31. Improvement Kata

- **Target condition:** validator PASS + kernel validate PASS + renderer zero broken links + cold reader finds the strategy/stack/receipts + first probes executed.
- **Current condition:** attempts 1–6 failed; attempt 7 is the experiment.
- **Next experiment:** stage the `46`-session corpus and the DP1–DP3 schema. **Reflection:** recorded after the gates report.

## 32. Theory of Constraints

- The bottleneck is verified substrate work, not prose. It is elevated by running the instruments first and making the gates executable; the metric is receipts per claim and probes completed, not words produced.

## 33. Lean Flow / JIT / Andon

- Work is pulled only when the next gate needs it: instruments → strategy/stack → validator → kernel → renderer → cold reader → first probes. No inventory of unneeded analysis.
- **Andon:** any gate failure stops the line. The first kernel run pulled the andon on an invalid enum; the line stopped, the schema was read, and the run was corrected rather than bypassed.

## 34. OODA

- **Observe:** the thread's ingredients and the rig's records. **Orient:** DP1–DP5 + the 40/8 + the kernel. **Decide:** dual-track + fresh repo. **Act:** this repo and its probes. The loop's quality is measured by fewer corrections per revision.

## 35. Lean Startup

- **Hypothesis:** a rig-grounded, fully-executed 40/8 with real instruments and a real kernel run passes the pair's bar and survives the first probes.
- **Minimum experiment:** this repo + the next two probes (corpus, schema). **Metric:** pair acceptance + probe receipts. **Pivot/persevere:** decided on the pair's verdict.

## 36. Senge Learning Organization

- The system pattern: sessions generate fluent artifacts from partial sources and call it strategy. The intervention is structural (real-work-first + pre-registration + gates), not exhortation. This run is the concrete case.

## 38. Retrospective / Prime Directive

- Time-boxed to the run record. Owner: this repo. Next review: the pair's word. No retro theater — the only scheduled change is the one in Double-Loop (deliverable = real strategy + stack, comment downstream).

## 39. OKRs

- **Objective:** a rig-grounded strategy and stack plan the pair accepts, with the first probes executed.
- **Key results:** validator PASS; kernel CEG + decision validation PASS; renderer zero broken links; cold reader finds the strategy/stack/receipts; plugin/E8/read-restore/WASI receipts present; corpus + schema probes staged. Artifact count is explicitly not a key result.

## 40. TWI Job Instruction

- **Teach:** `STRATEGY.md`, `STACK.md`, `RIG.md`, `kernel/run.sh`, `render_site.py`. **Test:** the validator, the renderer link-check, the instrument receipts, and the cold-reader probe. **Follow-up:** a fresh session must be able to re-run the gates unaided — the discovery probe is that test, and its result is recorded verbatim.