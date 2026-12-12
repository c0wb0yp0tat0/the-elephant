"""Run the actual gate on a miniature Git tree and a changed checkout."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_pin_gate_checks_checkout_not_just_blobs(tmp_path):
    def git(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)

    kernel = tmp_path / "kernel"
    kernel.mkdir()
    sample = tmp_path / "entry.txt"
    sample.write_bytes(b"original\n")
    (kernel / "engine-manifest.txt").write_text(
        "entry.txt\nkernel/engine-manifest.txt\nkernel/receipts.json\n", encoding="utf-8")
    digest = hashlib.sha256(sample.read_bytes()).hexdigest()
    (kernel / "receipts.json").write_text(json.dumps({"algorithm": "sha256", "files": {"entry.txt": digest}}))
    git("init", "-q")
    git("config", "core.autocrlf", "false")
    git("add", ".")
    git("-c", "user.name=test", "-c", "user.email=test@example.invalid", "commit", "-qm", "fixture")
    workflow = yaml.safe_load((ROOT / ".github/workflows/pin-check.yml").read_text(encoding="utf-8"))
    script = workflow["jobs"]["pins"]["steps"][-1]["run"]
    assert script == "python3 kernel/check_pins.py"

    def gate():
        return subprocess.run([sys.executable, str(ROOT / "kernel/check_pins.py")], cwd=tmp_path,
                              capture_output=True, text=True)

    assert gate().returncode == 0
    sample.write_bytes(b"original\r\n")
    result = gate()
    assert result.returncode != 0 and "entry.txt" in result.stdout + result.stderr
