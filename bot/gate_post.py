#!/usr/bin/env python3
"""gate_post — the pre-post gate for hand-commented public posts.

Every public post from this rig runs through the machine BEFORE it lands:
1. 40/8 trio measurement on the exact comment text (reply-check / strict / lp-loop)
2. ARK kernel record (artifact -> claim -> decision -> exports -> validations)
3. only then, if --post is given, the comment is posted and its URL returned

Never "chance" the check for intent: the measurement prints as-is; a short
note measures as a short note. The record binds the post to its numbers.
Usage:
  python3 bot/gate_post.py <comment-file.md> \
      --repo c0wb0yp0tat0/the-elephant --issue 6 [--post]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ARK = os.environ.get("ARK", "academic-research-kernel")
MAP = os.environ.get(
    "ELEPHANT_PROCESS_MAP",
    str(ROOT.parent.parent / "drop" / "rfc143379-20261125-reply-stage" / "PROCESS-MAP-20261206.md"),
)
CHECKERS = ["40-8-reply-check.py", "40-8-reply-strict.py", "lp-loop-check.py"]
DEPENDENCIES = ["map_40_8.py", "check-40-8-map.py"]


def measure(comment_path: Path, ops_ref: str, process_map: Path) -> tuple[dict, dict]:
    commit = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "--verify", "--end-of-options", f"{ops_ref}^{{commit}}"],
        capture_output=True, text=True, check=True, timeout=60).stdout.strip()
    inputs = {}
    with tempfile.TemporaryDirectory(prefix="elephant-measure-") as temp:
        directory = Path(temp)
        for name in [*DEPENDENCIES, *CHECKERS]:
            result = subprocess.run(
                ["git", "-C", str(ROOT), "show", f"{commit}:kernel/{name}"],
                capture_output=True, check=True, timeout=60)
            (directory / name).write_bytes(result.stdout)
            inputs[name] = hashlib.sha256(result.stdout).hexdigest()
        map_bytes = process_map.read_bytes()
        map_path = directory / "process-map.md"
        map_path.write_bytes(map_bytes)
        inputs["process-map.md"] = hashlib.sha256(map_bytes).hexdigest()
        env = dict(os.environ, ELEPHANT_REPLY=str(comment_path), ELEPHANT_PROCESS_MAP=str(map_path))
        validator = subprocess.run([sys.executable, str(directory / "check-40-8-map.py")],
                                   capture_output=True, text=True, env=env, timeout=120)
        if validator.returncode != 0:
            raise RuntimeError(f"map validation failed: {(validator.stderr or validator.stdout).strip()[:300]}")
        out = {}
        for name in CHECKERS:
            r = subprocess.run([sys.executable, str(directory / name)], capture_output=True, env=env, timeout=120)
            stdout = r.stdout.decode("utf-8")
            stderr = r.stderr.decode("utf-8")
            expected = 14 if name == "lp-loop-check.py" else 40
            match = re.search(r"^(?:40/8 composition[^\n]*?|LP-loop check) — (\d+)/(\d+) ", stdout, re.M)
            if (r.returncode not in (0, 1) or not match or int(match[2]) != expected
                    or int(match[1]) > expected or (r.returncode == 0) != (int(match[1]) == expected)):
                raise RuntimeError(f"{name}: invalid measurement (exit {r.returncode}): {(stderr or stdout).strip()[:300]}")
            lines = (stdout or stderr).strip().splitlines()
            out[name] = {"exit": r.returncode, "signal": lines[-1] if lines else "",
                         "stdout_sha256": hashlib.sha256(r.stdout).hexdigest()}
    return out, {"ops_commit": commit, "inputs": inputs}


def kernel_record(comment_path: Path, sha: str, url: str, measurements: dict, provenance: dict) -> None:
    db = ROOT / "bot" / "ledger.db"
    short = sha[:12]
    issue = url.rstrip("/").split("/")[-1] if "issues/" in url else "x"
    legacy_id = f"comment-{short}-i{issue}" if issue != "x" else f"comment-{short}-x"
    if db.exists():
        with sqlite3.connect(f"{db.resolve().as_uri()}?mode=ro", uri=True) as conn:
            if conn.execute("SELECT 1 FROM artifacts WHERE artifact_id = ?", (legacy_id,)).fetchone():
                raise RuntimeError(f"ambiguous legacy publication record {legacy_id}; reconcile before retry")
    scope = f"i{issue}-{hashlib.sha256(url.encode('utf-8')).hexdigest()[:16]}"
    payload = json.dumps({"expression": "sha256 of the comment body", "result": sha,
                          "verified": True, "backend": "sha256sum",
                          "inputs": {"measurement": json.dumps(measurements, sort_keys=True),
                                     "provenance": json.dumps(provenance, sort_keys=True)}})
    def run(*a):
        subprocess.run([ARK, "ledger", "--db", str(db), *a], check=True, capture_output=True, text=True, timeout=180)
    try:
        run("--action", "register-artifact", "--artifact-id", f"comment-{short}-{scope}", "--artifact-kind", "computation_artifact",
            "--locator", url, "--payload-json", payload)
    except subprocess.CalledProcessError as e:
        err = (e.stderr or e.stdout or "").lower()
        if "collision" in err or "already exists" in err or "unique" in err:
            print(f"[kernel] {short} already recorded — refusing to re-record or re-post")
            raise SystemExit(2)
        raise
    run("--action", "add-claim", "--claim-id", f"c-{short}-{scope}", "--claim-type", "decision",
        "--locator", url, "--stance", "supports", "--text", f"Comment {short} measured and recorded before posting.",
        "--artifact-id", f"comment-{short}-{scope}")
    run("--action", "record-decision", "--decision-id", f"d-{short}-{scope}",
        "--title", f"Post comment {short}", "--rationale", "Measured by 40/8 trio and recorded in the kernel before posting.",
        "--status", "active", "--verdict", "positive")
    prefix = f"comment-{short}-{scope}"
    run("--action", "export-ceg", "--output", str(ROOT / "bot" / "receipts" / f"{prefix}-ceg.json"))
    run("--action", "validate-ceg", "--output", str(ROOT / "bot" / "receipts" / f"{prefix}-validation.json"))
    run("--action", "export-decisions", "--output", str(ROOT / "bot" / "receipts" / f"{prefix}-decisions.json"))
    run("--action", "validate-decisions", "--output", str(ROOT / "bot" / "receipts" / f"{prefix}-decisions-validation.json"))
    print(f"[kernel] recorded {short} in {db.name}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("comment", type=Path)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--issue", required=True)
    ap.add_argument("--post", action="store_true", help="post after measure + record (default: measure only)")
    ap.add_argument("--ops-ref", default="origin/ops-state")
    ap.add_argument("--process-map", type=Path, default=Path(MAP))
    args = ap.parse_args()

    body_bytes = args.comment.read_bytes()
    body = body_bytes.decode("utf-8")
    sha = hashlib.sha256(body_bytes).hexdigest()
    url = f"https://github.com/{args.repo}/issues/{args.issue}"

    with tempfile.TemporaryDirectory(prefix="elephant-comment-") as temp:
        snapshot = Path(temp) / "comment.md"
        snapshot.write_bytes(body_bytes)
        measurements, provenance = measure(snapshot, args.ops_ref, args.process_map)
        print("=== 40/8 measurement (as-is, not chanced) ===")
        for name, m in measurements.items():
            print(f"{name:12s} exit={m['exit']} :: {m['signal']}")
        kernel_record(snapshot, sha, url, measurements, provenance)
    if args.post:
        out = subprocess.run(
            ["gh", "api", f"repos/{args.repo}/issues/{args.issue}/comments", "-X", "POST",
             "-f", f"body={body}"],
            capture_output=True, text=True, timeout=90)
        if out.returncode != 0:
            print("[post] FAILED — comment NOT posted (kernel record exists):", out.stderr.strip()[:200], file=sys.stderr)
            return 1
        posted = json.loads(out.stdout)
        print(f"[post] {posted['html_url']}")
    else:
        print("[post] skipped (--post not given); record ready")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
