[← map](../NAVIGATION.md) · [answer](../ANSWER.md) · [plan](../PLAN.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Applied holds — the elephant run (section 2 scope)

## 26. Poka-Yoke

- The scope rule blocks the known failure mode: section 2 only, captured verbatim before any generation; everything outside the named section is excluded by construction.
- The can't-do list blocks the known plugin failure modes before code exists.
- `validation/validate_run.py` blocks a malformed run record/artifact mechanically.
- The kernel's STRICT schema rejects invalid evidence enums; the first kernel attempt failed exactly this way and was corrected, not bypassed.
- The word gate blocks any public post; the private repo blocks accidental exposure.

## 27. Transactive Memory

| Knowledge | Route |
|---|---|
| Section 2 source + chart | xngg1021's comment 7442867660; captured at `kernel/evidence/` |
| Host patches | kvnloo (external dependency, named) |
| Kernel semantics | xngg1021's `academic-research-kernel` source + `audit-paper` skill |
| Read contour | 3oltan-seo's contour; read kit receipt `3ff6aee4…` |
| Regression tracker | #143547, maintained voluntarily by dokterdok (community, not Nous) |
| The word | the pair (operator + cousin) |
| The decision on the RFC | ZacharyThomasStone / the room |

## 29. Pre-Mortem

- **The scope truncates again** → the full source is captured first and the cold reader is asked for the whole section; a miss stops the line.
- **The external push never lands** → the stack waits; the receipts stand; the direction is unchanged.
- **The plugin path stalls** → the can't-do list and the courtesy queue still hold; no timeline was promised.
- **The answer reads as surrender** → the courtesy queue, the ownership stance, and the receipts are named in the answer itself; red-team counter 1 owns this.
- **The private repo leaks** → no secrets in it; the kernel ledger is local; nothing public references it before the word.
- **The run is method-theater again** → the executable gates are the mitigation; a failed gate stops the line.

## 30. A3

- **Context:** section 2 was acknowledged; a measured answer is owed.
- **Current condition:** three attempts rejected (section 1 included; method-as-document; Q&A-only truncation).
- **Target condition:** a validated run the pair accepts, covering the whole section.
- **Root cause:** artifacts were generated before the full named source was captured.
- **Countermeasure:** capture section 2 verbatim first + executable gates (validator, kernel, renderer, cold reader).
- **Follow-up:** score the pair's verdict against the calibration ledger; fold the outcome into the next prior.

## 31. Improvement Kata

- **Target condition:** validator PASS + kernel validate PASS + renderer with zero broken links + cold reader finds the full scope + pair acceptance.
- **Current condition:** attempts 1–3 failed; attempt 4 is the experiment.
- **Next experiment:** this run. **Reflection:** recorded in run-level feedback after the gates report.

## 32. Theory of Constraints

- The bottleneck is full-source capture and validation, not writing. It is elevated by capturing section 2 verbatim first and making the gates executable; the metric is gate PASS and full-scope coverage, not words produced.

## 33. Lean Flow / JIT / Andon

- Work is pulled only when the next gate needs it: source capture → artifacts → validator → kernel → renderer → cold reader → word. No inventory of unneeded analysis.
- **Andon:** any gate failure stops the line. The first kernel run pulled the andon on an invalid enum; the line stopped, the schema was read, and the run was corrected rather than bypassed.

## 34. OODA

- **Observe:** the corrections and the full section 2. **Orient:** the 40/8 map + the kernel skill + the captured source. **Decide:** rebuild on the whole section. **Act:** this repo. The loop's quality is measured by fewer corrections per revision.

## 35. Lean Startup

- **Hypothesis:** a full-section-2, fully-executed 40/8 with a real kernel run and a fully rendered repo passes the pair's bar.
- **Minimum experiment:** this repo. **Metric:** pair acceptance (not artifact count). **Pivot/persevere:** decided on the pair's verdict.

## 36. Senge Learning Organization

- The system pattern: sessions generate fluent artifacts from partial sources, producing confident truncation. The intervention is structural (capture the named source whole + gates), not exhortation. This run is the concrete case.

## 38. Retrospective / Prime Directive

- Time-boxed to the run record. Owner: this repo. Next review: the pair's word. No retro theater — the only scheduled change is the one in Double-Loop (deliverable = the measured answer to the whole candid section).

## 39. OKRs

- **Objective:** a measured answer to the whole of section 2 that the pair accepts.
- **Key results:** validator PASS; kernel CEG + decision validation PASS; renderer with zero broken links; cold reader finds the ownership stance, Q1/Q2/Q3, and the closing wish; pair acceptance. Artifact count is explicitly not a key result.

## 40. TWI Job Instruction

- **Teach:** `kernel/run.sh`, `render_site.py`, and the README give the steps. **Test:** the validator, the renderer link-check, and the cold-reader probe. **Follow-up:** a fresh session must be able to re-run the gates unaided — the discovery probe is that test, and its result is recorded verbatim.