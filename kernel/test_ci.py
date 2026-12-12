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


def test_replay_and_verification_both_run_offline_as_the_runner():
    import re
    wf = yaml.safe_load((ROOT / ".github/workflows/merge-receipt.yml").read_text(encoding="utf-8"))
    replay = wf["jobs"]["replay"]
    script, = [s["run"] for s in replay["steps"] if "run" in s]
    assert "docker run --rm --network none" in script
    assert '--user "$(id -u):$(id -g)"' in script
    assert "--cap-drop=ALL" in script and "--security-opt=no-new-privileges" in script
    assert re.search(r"python:3\.12-bookworm@sha256:[0-9a-f]{64}\b", script)
    invocations = [line.strip() for line in script.splitlines() if "kernel/merge_receipt.py" in line]
    assert len(invocations) == 2
    assert all(line.startswith('"${isolated[@]}" python kernel/merge_receipt.py ') for line in invocations)
    assert "--base" in invocations[0] and "--verify" in invocations[1]
    assert "continue-on-error" not in replay and not any(s.get("continue-on-error") for s in replay["steps"])


def test_scheduled_verification_installs_ark_before_bot_tests():
    wf = yaml.safe_load((ROOT / ".github/workflows/backlog-watch.yml").read_text(encoding="utf-8"))
    runs = [step.get("run", "") for step in wf["jobs"]["verify"]["steps"]]
    suite = next(i for i, cmd in enumerate(runs) if "-m pytest proto" in cmd)
    assert any("-r requirements.txt" in cmd for cmd in runs[:suite])
    assert "academic-research-kernel==3.1.0" in (ROOT / "requirements.txt").read_text(encoding="utf-8")
