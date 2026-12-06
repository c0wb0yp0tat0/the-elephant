[← map](NAVIGATION.md) · [answer](ANSWER.md) · [plan](PLAN.md) · [run record](run-record.md) · [kernel](kernel/)

# Capture pipeline — source→artifact lineage (mechanism 24)

## Harvest (full fidelity)

- xngg1021's finale, comment 7442867660 §2 — captured verbatim in the kernel evidence receipt `xngg-finale-7442867660` (query, source, locators, claims, generated_at). No paraphrase is treated as the source.
- Our acknowledgment, comment 7443644943 — captured in evidence receipt `ack-7443644943`.
- The read kit's receipt — captured as `kernel/read-kit-receipt.json` (sha256 `3ff6aee4…`).

## Refine

- `PLAN.md` — the obligations refined into Q1/Q2/Q3 with receipts and honest limits. §1 appears only as Q2 stack inputs.

## Full-Fidelity Distill

- `ANSWER.md` and `workers/worker-1/artifact.md` — the three answers distilled without dropping the numbers, the courtesy queue, or the can't-do boundary.

## Fold

- `run-record.md` — the run, the gates, and the 40/40 composition check folded into one record. The kernel ledger folds the claims, decisions, and byte-pins.

## Retokenize-on-Save

- `README.md` is the index: scope, method, files, gate. It is regenerated whenever the file set changes so a cold reader can orient without the source thread.

## Reconciliation

- Every artifact is byte-pinned in `kernel/receipts.json` and registered as a computation artifact in the kernel ledger; the CEG's identity claim (C5) binds them. Index and source reconcile by hash, not by assertion.