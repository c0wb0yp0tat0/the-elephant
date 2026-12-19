# The ARK adapter — Elephant → ARK 3.2.0

The Elephant tracks the work and decides what needs revisiting. The ARK adapter
turns one piece of that work (a **case**) into evidence and computation
receipts on the ARK record. One case = one ledger DB.

It sits on slice #25's byte checks (`kernel/ark.py`: `validate_bytes`,
`graph_errors`, `ark_version` …) — those are called, not re-implemented.

## Verbs (`kernel/ark_adapter.py`)

- `case_new(db, title)` — a case handle (the DB is materialised by the first receipt)
- `case_receipt(db, artifact_id, payload, kind="data_snapshot")` — register an artifact (JSON object payload)
- `case_claim(db, claim_id, text, artifact_id, claim_type="empirical_finding")`
- `case_link(db, claim_id, target_claim_id, relation="refines")`
- `case_decision(db, decision_id, title, rationale, verdict="inconclusive", status="active")`
- `case_validate(db)` → `validate-ceg` + `validate-decisions`
- `case_export(db, out_prefix)` → `<out_prefix>-ceg.json`, `<out_prefix>-decisions.json`
- `case_bytes_check(ceg_path, decisions_path, kernel_dir)` → `ark_version`, `validate_bytes`, `bytes_ok`

## Run

Use the interpreter that has ARK 3.2.0 installed (so `importlib.metadata` sees it):

```
/tmp/ark32-venv/bin/python -m pytest checks/test_ark_adapter.py -q
ARK_BIN=/tmp/ark32-venv/bin/academic-research-kernel
```

## Invariants carried from the record

- provenance is store-scoped (path-bound HMAC): a copy or an import does not carry
  kernel-executed edges; the collector must earn its own in its store.
- the public demo key is store-local integrity only, not authenticity; the
  authenticity path is a private per-run key (`ARK_EXECUTION_KEY_HEX`).
- artifact ids are global; the claim digest is immutable.
- keep the full request beside any result you want to reproduce.

## First cases (2026-12-19)

- the install contract (`5a03a72`): `drop/ark-adapter-20261219/`
- the open PR queue (#23–#28, #39–#42): `drop/ark-adapter-20261219/`
- the five slices (#23–#27): `drop/ark-adapter-20261219/slices/`
