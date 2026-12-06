#!/usr/bin/env python3
"""Record a backlog digest in the academic-research-kernel ledger."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: record_digest.py <digest.json> <receipts-dir>", file=sys.stderr)
        return 2
    digest_path = Path(sys.argv[1])
    receipts_dir = Path(sys.argv[2])
    receipts_dir.mkdir(parents=True, exist_ok=True)
    digest = json.loads(digest_path.read_text(encoding="utf-8"))
    sha = hashlib.sha256(digest_path.read_bytes()).hexdigest()
    short = sha[:12]
    ark = shlex.split(os.environ.get("ARK", "/root/workspace/repos/academic-research-kernel/.venv/bin/academic-research-kernel"))
    db = str(Path(__file__).resolve().parent / "ledger.db")

    def run(*args: str) -> None:
        subprocess.run([*ark, "ledger", "--db", db, *args], check=True, timeout=180)

    run("--action", "register-artifact", "--artifact-id", f"digest-{short}",
        "--artifact-kind", "computation_artifact", "--locator", str(digest_path),
        "--payload-json", json.dumps({
            "expression": "sha256 of the backlog watch digest",
            "result": sha,
            "verified": True,
            "backend": "sha256sum",
            "inputs": {"changes": len(digest.get("changes", [])), "items": digest.get("item_count", 0)},
        }))
    run("--action", "add-claim", "--claim-id", f"D{short}", "--claim-type", "decision",
        "--locator", str(digest_path), "--stance", "supports",
        "--text", f"Backlog digest {short} requires human review before any upstream action.",
        "--artifact-id", f"digest-{short}")
    run("--action", "record-decision", "--decision-id", f"d-{short}",
        "--title", f"Human review for backlog digest {short}",
        "--rationale", "Read-only upstream digest; no comments, labels, closes, or assignments were written.",
        "--status", "active", "--verdict", "positive")
    run("--action", "export-ceg", "--output", str(receipts_dir / f"digest-{short}-ceg.json"))
    run("--action", "validate-ceg")
    run("--action", "export-decisions", "--output", str(receipts_dir / f"digest-{short}-decisions.json"))
    run("--action", "validate-decisions")
    print(f"recorded digest {short}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())