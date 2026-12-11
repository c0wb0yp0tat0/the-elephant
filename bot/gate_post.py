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
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ARK = os.environ.get("ARK", "academic-research-kernel")
MAP = os.environ.get(
    "ELEPHANT_PROCESS_MAP",
    str(ROOT.parent.parent / "drop" / "rfc143379-20261125-reply-stage" / "PROCESS-MAP-20261206.md"),
)
# The 40/8 checkers live on ops-state (the razor moved them off main);
# materialize them per-run from the ops-state ref, falling back to the local
# checkout when the ref is unavailable (offline rig).
CHECKERS = ["40-8-reply-check.py", "40-8-reply-strict.py", "lp-loop-check.py"]
MEASURE_DIR = Path(os.environ.get("ELEPHANT_MEASURE_DIR", str(Path("/tmp/neg-check/measures"))))


def _resolve_checkers() -> dict:
    available = {}
    MEASURE_DIR.mkdir(parents=True, exist_ok=True)
    for name in CHECKERS:
        local = ROOT / "kernel" / name
        if local.exists():
            available[name] = local
            continue
        out = subprocess.run(
            ["git", "-C", str(ROOT), "show", f"origin/ops-state:kernel/{name}"],
            capture_output=True, text=True, timeout=60)
        if out.returncode == 0:
            target = MEASURE_DIR / name
            target.write_text(out.stdout, encoding="utf-8")
            available[name] = target
    return available


def measure(comment_path: Path) -> dict:
    env = dict(os.environ, ELEPHANT_REPLY=str(comment_path), ELEPHANT_PROCESS_MAP=str(MAP))
    out = {}
    checkers = _resolve_checkers()
    missing = set(CHECKERS) - set(checkers)
    if missing:
        raise RuntimeError(f"missing measurement checkers: {', '.join(sorted(missing))}")
    for name in CHECKERS:
        script = checkers[name]
        r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, env=env, timeout=120)
        expected = 14 if name == "lp-loop-check.py" else 40
        match = re.search(r"^(?:40/8 composition[^\n]*?|LP-loop check) — (\d+)/(\d+) ", r.stdout, re.M)
        if (r.returncode not in (0, 1) or not match or int(match[2]) != expected
                or int(match[1]) > expected or (r.returncode == 0) != (int(match[1]) == expected)):
            raise RuntimeError(f"{name}: invalid measurement (exit {r.returncode}): {(r.stderr or r.stdout).strip()[:300]}")
        line = (r.stdout or r.stderr).strip().splitlines()
        out[name] = {"exit": r.returncode, "signal": line[-1] if line else ""}
    return out


def kernel_record(comment_path: Path, sha: str, url: str, measurements: dict) -> None:
    db = ROOT / "bot" / "ledger.db"
    short = sha[:12]
    # Record ids are scoped by target thread: the same body posted to two
    # issues is two post events (two artifacts/claims/decisions), while the
    # body-level duplicate protection still works via per-thread ids.
    scope = f"i{url.rstrip('/').split('/')[-1]}" if "issues/" in url else "x"
    payload = json.dumps({"expression": "sha256 of the comment body", "result": sha,
                          "verified": True, "backend": "sha256sum",
                          "inputs": {k: f"{v['exit']}: {v['signal']}" for k, v in measurements.items()}})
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
    run("--action", "export-ceg", "--output", str(ROOT / "bot" / "receipts" / f"comment-{short}-ceg.json"))
    run("--action", "validate-ceg", "--output", str(ROOT / "bot" / "receipts" / f"comment-{short}-validation.json"))
    run("--action", "export-decisions", "--output", str(ROOT / "bot" / "receipts" / f"comment-{short}-decisions.json"))
    run("--action", "validate-decisions", "--output", str(ROOT / "bot" / "receipts" / f"comment-{short}-decisions-validation.json"))
    print(f"[kernel] recorded {short} in {db.name}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("comment", type=Path)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--issue", required=True)
    ap.add_argument("--post", action="store_true", help="post after measure + record (default: measure only)")
    args = ap.parse_args()

    body = args.comment.read_text(encoding="utf-8")
    sha = hashlib.sha256(body.encode()).hexdigest()
    url = f"https://github.com/{args.repo}/issues/{args.issue}"

    measurements = measure(args.comment)
    print("=== 40/8 measurement (as-is, not chanced) ===")
    for name, m in measurements.items():
        print(f"{name:12s} exit={m['exit']} :: {m['signal']}")

    kernel_record(args.comment, sha, url, measurements)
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
