[← map](../NAVIGATION.md) · [answer](../ANSWER.md) · [plan](../PLAN.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Spine + schema/governance — the elephant run

## 1. Calibration Ledger (pre-committed)

- **Decision:** the measured answer (Q1 no / Q2 plugin-first / Q3 stop) is ready to be staged for the pair's word.
- **Confidence before outcome:** 0.65. Two prior attempts at this exact deliverable were rejected; canonical sources are now loaded and the gates are executable, which is why this is not lower.
- **Base rate:** 0/2 first-pass acceptances for this deliverable in this session line. The gate's job is to catch the rest.
- **Counter-evidence:** the answer could still over-promise Q2's timeline; the plan could still smuggle §1 scope back in; a cold reader could fail to find the three answers. Each has a check (red team, scope rule, discovery probe).
- **Scoring rule:** after the pair's review, score the outcome against this pre-commit in the run record. No post-hoc re-framing.

## 2. Failure-Type Triage

- **Preventable (process defect):** scope drift and row-list drift — generating before loading canonical sources. Response: standard work (canonical-source-first), poka-yoke (validator + kernel schema), not heroics.
- **Complex (emergent):** upstream merge behavior and community governance. Response: bounded probes and optionality, not prediction — Q1's numbers are quoted, not modeled.
- **Intelligent (informative):** xngg's elephant is a deliberate, evidence-backed answer. Response: treat it as evidence and adopt it; do not "fix" it.

## 3. Optionality Engineering

- The repo is additive and private; the answer is staged; nothing public moves without the word. Downside is capped at local rework.
- Q2's plugin path is a two-way door with the can't-do list as the boundary; the courtesy queue preserves the upstream option without spending the schedule on it.
- Probe criterion: validator PASS + kernel validate PASS + cold-reader success. Failing any one stops the line.

## 4. Cynefin Sense-Making

- **Domain: Complicated.** The obligations are legible (7442867660 §2) and the work is expert execution — canonical method + deterministic kernel. Not complex (no predictive probe needed), not chaotic (order exists), not clear (judgment was required and was corrected twice).
- Method follows domain: analyze with the relevant expertise; do not brainstorm new obligations.

## 6. Value of Information

- **High VOI:** verifying the answer's three claims against the finale text; kernel graph closure; the cold-reader probe; confirming no new cherry-pick offer exists and #54572 is untouched.
- **Low VOI (not bought):** re-deriving xngg's backlog counts; re-running the read kit beyond its confirmed receipt; any new measurement of upstream governance.
- **Stop rule:** the budget ceiling is this run. Further research requires a named decision it would change.

## 7. Double-Loop Escalation Gate

- The same failure class recurred twice (scope drift, then row-list drift). Single-loop fixes ("write a better list") failed twice, so the governing goal changed: **the deliverable is a measured answer produced by the method, not a document about the method.**
- Owner: this repo. Metric: observable evidence per mechanism + validator/kernel PASS — not row count. The change is recorded here and in the run record.

## 8. Deutero-Learning

- How the system learned: the operator's corrections were treated as evidence; the canonical catalog and the kernel's own skill were loaded before generating again.
- One process change feeds back: **canonical-source-first loading** — read the owning repo's catalog/skill/contract before producing any artifact that claims its method. Recorded for the next session in the run record's honest limits.

## 9. SDCA / Hold-the-Gain

- **Standard:** `run-record.md` + `kernel/run.sh` + the validator. **Owner:** this repo. **Cadence:** re-run the validator and kernel on every revision; the receipts must still match.
- **Removal trigger:** if a revision cannot point to observable evidence for a mechanism, the standard is dead documentation and gets removed rather than padded.

## 10. Base-Rate Sharpening

- Prior folded in: 0/2 accepted first passes for this deliverable. Confidence is set at 0.65, not 0.9, and the gates are mandatory before the answer is shown.
- Next fold: the pair's verdict on this run becomes the next prior; the raw attempts stay in the record.

## 11. Schema Envelope

- The worker artifact and summary follow the dispatch envelope: five required sections, integrity rules, no shared-index writes. `validation/validate_run.py` checks the contract mechanically.

## 12. Two-Way Door

- The repo is additive; the answer is staged; the kernel ledger is a local file. Rollback is exact: delete the repo directory and the GitHub repo, and nothing public has moved. Recovery was exercised when the wrong-named repo was abandoned in favor of this one.

## 13. Cynefin Context-Sensing Gate

- Before tool choice, the domain was classified Complicated (see §4). Tool choice follows: canonical catalog + deterministic kernel, not a generative multi-arm storm. The gate is re-checked if the pair's correction changes the domain.

## 14. Rollback-Note Debt Ledger

- Withdrawing the wash repo (`rfc143379-closeout`) disturbs: its commit history (deleted with it), the local clone at `/root/workspace/repos/rfc143379-closeout` (removed with it), and any reference to it (none in this repo — verified by search).
- Withdrawing the public #54572 offer would disturb a live thread for no benefit; it is left as-is and the dependency is named, not hidden.
- Withdrawing this repo disturbs nothing external: no public post references it.