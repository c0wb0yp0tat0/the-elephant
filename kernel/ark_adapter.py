"""Elephant -> ARK 3.2.0 adapter (prototype, 2026-12-19).

One case -> one ledger DB. Wraps the ARK 3.2.0 CLI only; it does not
re-implement schema validation (the ARK byte checks live in kernel/ark.py in
xngg1021's slice #25 and in the kernel itself).

Verbs shape: case-new -> case-receipt -> case-claim -> case-decision ->
case-validate -> case-export.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

ARK_BIN = (os.environ.get("ARK_BIN") or shutil.which("academic-research-kernel")
           or "/tmp/ark32-venv/bin/academic-research-kernel")
CLAIM_TYPES = {"empirical_finding", "theoretical_claim", "benchmark_result",
               "methodological_assertion", "generic_claim"}


def _ledger(db, action, **kw):
    cmd = [ARK_BIN, "ledger", "--db", str(db), "--action", action]
    for k, v in kw.items():
        if v is None:
            continue
        flag = "--" + k.replace("_", "-")
        if isinstance(v, bool):
            if v:
                cmd.append(flag)
        else:
            cmd += [flag, str(v)]
    proc = subprocess.run(cmd, cwd=str(Path(db).parent), capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"{action}: {proc.stdout[-600:]}{proc.stderr[-400:]}")
    return json.loads(proc.stdout)


def case_new(db, title):
    """Create (or reopen) a case ledger; the DB is materialised by the first receipt."""
    if not Path(db).exists():
        Path(db).parent.mkdir(parents=True, exist_ok=True)
    return {"case_path": str(db), "title": title}


def case_receipt(db, artifact_id, payload, kind="data_snapshot"):
    """Register an artifact from a dict payload (must be a JSON object)."""
    if not isinstance(payload, dict):
        raise TypeError("payload must be a JSON object")
    pfile = Path(db).with_suffix(".payload-" + artifact_id + ".json")
    pfile.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return _ledger(db, "register-artifact", artifact_id=artifact_id,
                   artifact_kind=kind, payload_file=str(pfile))


def case_claim(db, claim_id, text, artifact_id, claim_type="empirical_finding"):
    if claim_type not in CLAIM_TYPES:
        raise ValueError(claim_type)
    return _ledger(db, "add-claim", claim_id=claim_id, text=text,
                   claim_type=claim_type, artifact_id=artifact_id)


def case_link(db, claim_id, target_claim_id, relation="refines"):
    return _ledger(db, "link-claims", claim_id=claim_id,
                   target_claim_id=target_claim_id, relation=relation)


def case_decision(db, decision_id, title, rationale,
                  verdict="inconclusive", status="active"):
    return _ledger(db, "record-decision", decision_id=decision_id, title=title,
                   rationale=rationale, verdict=verdict, status=status)


def case_validate(db):
    ceg = _ledger(db, "validate-ceg")
    dec = _ledger(db, "validate-decisions")
    return {"ceg": ceg, "decisions": dec,
            "valid": bool(ceg.get("valid")) and bool(dec.get("valid"))}


def case_export(db, out_prefix):
    ceg = _ledger(db, "export-ceg", output=str(out_prefix) + "-ceg.json")
    dec = _ledger(db, "export-decisions", output=str(out_prefix) + "-decisions.json")
    return {"ceg": ceg, "decisions": dec}


def case_bytes_check(ceg_path, decisions_path, kernel_dir):
    """The slice #25 gate: kernel.ark.validate_bytes on the exported pair."""
    import sys

    if str(kernel_dir) not in sys.path:
        sys.path.insert(0, str(kernel_dir))
    from kernel import ark  # noqa: E402

    res: dict[str, object] = {"ark_version": ark.ark_version()}
    try:
        check = ark.validate_bytes(Path(ceg_path).read_bytes(),
                                   Path(decisions_path).read_bytes())
        res["validate_bytes"] = check
        res["bytes_ok"] = (isinstance(check, dict)
                           and not check.get("errors")
                           and "graph_sha256" in check)
    except Exception as exc:  # noqa: BLE001
        res["bytes_ok"] = False
        res["bytes_error"] = str(exc)
    return res
