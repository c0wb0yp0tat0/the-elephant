"""Read-only CI contract; these assertions do not claim a remote run."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_required_checks_have_matching_triggers():
    import json
    names = set()
    for filename in ("tests", "pin-check", "merge-receipt"):
        path = ROOT / f".github/workflows/{filename}.yml"
        wf = yaml.safe_load(path.read_text(encoding="utf-8"))
        triggers = wf.get("on", wf.get(True))
        assert {"pull_request", "merge_group", "push"} <= set(triggers)
        assert "mac/verified-recut" in triggers["push"]["branches"]
        assert wf["permissions"] == {"contents": "read"}
        for job in wf["jobs"].values():
            for step in job.get("steps", []):
                if step.get("uses", "").startswith("actions/checkout@"):
                    assert step["with"]["persist-credentials"] is False
        names.update(wf["jobs"])
    rules = json.loads((ROOT / ".github/main-rules.json").read_bytes())["rules"]
    checks = next(r for r in rules if r["type"] == "required_status_checks")
    wanted = {x["context"] for x in checks["parameters"]["required_status_checks"]}
    assert wanted == {"pins", "test", "merge-receipt"} <= names


def test_scheduled_verification_installs_ark_before_bot_tests():
    wf = yaml.safe_load((ROOT / ".github/workflows/backlog-watch.yml").read_text(encoding="utf-8"))
    runs = [step.get("run", "") for step in wf["jobs"]["verify"]["steps"]]
    suite = next(i for i, cmd in enumerate(runs) if "-m pytest proto" in cmd)
    assert any("-r requirements.txt" in cmd for cmd in runs[:suite])
    assert "academic-research-kernel==3.1.0" in (ROOT / "requirements.txt").read_text(encoding="utf-8")
