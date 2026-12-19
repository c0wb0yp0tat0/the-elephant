"""The ARK case adapter: one case = one ledger; slice #25's byte gate last."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kernel import ark_adapter as A  # noqa: E402


def _case(tmp_path):
    db = tmp_path / "case.db"
    A.case_new(db, "test case")
    A.case_receipt(db, "LR-1", {"probe": "value-1"})
    A.case_claim(db, "lc-1", "The receipt LR-1 records value-1.", "LR-1")
    A.case_decision(db, "d1", "test decision", "no merge call")
    return db


def test_case_roundtrip(tmp_path):
    db = _case(tmp_path)
    v = A.case_validate(db)
    assert v["valid"] and v["ceg"]["valid"] and v["decisions"]["valid"]
    A.case_export(db, tmp_path / "case")
    assert (tmp_path / "case-ceg.json").exists()
    assert (tmp_path / "case-decisions.json").exists()


def test_bytes_gate_passes(tmp_path):
    db = _case(tmp_path)
    A.case_export(db, tmp_path / "case")
    res = A.case_bytes_check(tmp_path / "case-ceg.json", tmp_path / "case-decisions.json", ROOT)
    assert res["bytes_ok"] is True
    vb = res["validate_bytes"]
    assert isinstance(vb, dict) and "graph_sha256" in vb


def test_bytes_gate_refutes_mutated_export(tmp_path):
    db = _case(tmp_path)
    A.case_export(db, tmp_path / "case")
    doc = json.loads((tmp_path / "case-ceg.json").read_text())
    doc["claims"][0]["text"] += " (mutated)"
    (tmp_path / "case-ceg.json").write_text(json.dumps(doc))
    res = A.case_bytes_check(tmp_path / "case-ceg.json", tmp_path / "case-decisions.json", ROOT)
    assert res["bytes_ok"] is False


def test_bytes_gate_refuses_non_raising_failure(tmp_path, monkeypatch):
    """F7 regression: validate_bytes returning a failure dict (not raising) -> bytes_ok False."""
    import kernel.ark as kark
    db = _case(tmp_path)
    A.case_export(db, tmp_path / "case")
    monkeypatch.setattr(kark, "validate_bytes", lambda g, d: {"errors": ["stub failure"]})
    res = A.case_bytes_check(tmp_path / "case-ceg.json", tmp_path / "case-decisions.json", ROOT)
    assert res["bytes_ok"] is False
