"""Backlog watch: poll NousResearch/hermes-agent's event stream, diff, write a
receipt-backed digest, and notify the human gate through a private GitHub issue.

Read-only upstream. No comments, labels, closes, or assignments are written to
NousResearch/hermes-agent. The only writes are to this private repo's issue
tracker (the human inbox) and local state/receipts.

Polling design: one conditional request to the repository events endpoint per
run (ETag / If-None-Match; 304s are free), plus the two search queries. Item
details are fetched only for items that actually moved. Webhooks would be the
real-time answer, but they require an app installed on the upstream repo.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

UPSTREAM = "NousResearch/hermes-agent"
TRACKED = [143379, 141876, 54572, 72269, 116673, 118, 115, 116, 139606, 121543]
SEARCHES = [
    "repo:NousResearch/hermes-agent is:open label:tool/memory",
    "repo:NousResearch/hermes-agent is:open label:area/compression",
]
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STATE = Path.home() / ".hermes" / "state" / "backlog-watch.json"
DEFAULT_OUT = ROOT / "bot" / "outbox"


def _run(cmd: list[str], timeout: int = 90) -> subprocess.CompletedProcess:
    last = None
    for attempt in range(3):
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        if out.returncode == 0:
            return out
        last = out
        if attempt < 2:
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"command failed: {' '.join(cmd)}: {last.stderr.strip() if last else ''}")


def gh_json(args: list[str]):
    return json.loads(_run(["gh", "api", *args]).stdout)


def search_numbers(query: str) -> list[int]:
    out = _run(["gh", "api", "search/issues", "--method", "GET", "-f", f"q={query}", "--jq", ".items[:25] | map(.number)"])
    return json.loads(out.stdout or "[]")


def snapshot_issue(number: int) -> dict:
    issue = gh_json([f"repos/{UPSTREAM}/issues/{number}"])
    comments = gh_json([f"repos/{UPSTREAM}/issues/{number}/comments?per_page=100"])
    last = comments[-1] if comments else None
    return {
        "number": number,
        "title": issue["title"],
        "state": issue["state"],
        "labels": sorted(label["name"] for label in issue.get("labels", [])),
        "updated_at": issue["updated_at"],
        "comments": len(comments),
        "last_comment_id": last["id"] if last else None,
        "last_comment_user": last["user"]["login"] if last else None,
        "last_comment_at": last["created_at"] if last else None,
        "last_comment_preview": (last["body"] or "")[:240] if last else "",
    }


def snapshot(numbers: list[int]) -> dict:
    return {str(n): snapshot_issue(n) for n in numbers}


def diff(prev: dict, curr: dict) -> list[dict]:
    changes = []
    for key, snap in curr.items():
        if key not in prev:
            changes.append({"type": "new", "number": snap["number"], "title": snap["title"], "state": snap["state"]})
            continue
        old = prev[key]
        if old["state"] != snap["state"]:
            changes.append({"type": "state", "number": snap["number"], "from": old["state"], "to": snap["state"]})
        if old["labels"] != snap["labels"]:
            changes.append({"type": "labels", "number": snap["number"], "from": old["labels"], "to": snap["labels"]})
        if old["comments"] != snap["comments"]:
            changes.append({
                "type": "comments", "number": snap["number"],
                "from": old["comments"], "to": snap["comments"],
                "user": snap["last_comment_user"], "preview": snap["last_comment_preview"],
            })
        elif old["updated_at"] != snap["updated_at"]:
            changes.append({"type": "updated", "number": snap["number"], "at": snap["updated_at"]})
    for key, old in prev.items():
        if key not in curr:
            changes.append({"type": "left_scope", "number": old["number"], "title": old.get("title", "")})
    return changes


def conditional_events(etag: str | None):
    """One conditional request to the repo event stream. Returns (status, etag, events)."""
    cmd = ["gh", "api", "-i", f"repos/{UPSTREAM}/events?per_page=100"]
    if etag:
        cmd += ["-H", f"If-None-Match: {etag}"]
    raw = ""
    for attempt in range(3):
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        raw = out.stdout.replace("\r\n", "\n")
        if "HTTP/" in raw.split("\n", 1)[0]:
            break
        if attempt < 2:
            time.sleep(2 * (attempt + 1))
    head, _, body = raw.partition("\n\n")
    lines = head.splitlines()
    status = int(lines[0].split()[1]) if lines and lines[0].startswith("HTTP/") else 0
    headers = {}
    for line in lines[1:]:
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.lower()] = value.strip()
    events = json.loads(body) if status == 200 and body.strip() else []
    return status, headers.get("etag"), events


def event_info(event: dict):
    kind = event.get("type")
    payload = event.get("payload", {})
    actor = (event.get("actor") or {}).get("login")
    if kind == "IssuesEvent":
        issue = payload.get("issue", {})
        return {"number": issue.get("number"), "event": "issue", "action": payload.get("action"),
                "title": issue.get("title", ""), "user": actor}
    if kind == "IssueCommentEvent":
        issue = payload.get("issue", {})
        comment = payload.get("comment", {})
        return {"number": issue.get("number"), "event": "comment", "action": payload.get("action"),
                "title": issue.get("title", ""), "user": (comment.get("user") or {}).get("login") or actor,
                "preview": (comment.get("body") or "")[:240]}
    if kind == "PullRequestEvent":
        pr = payload.get("pull_request", {})
        return {"number": pr.get("number"), "event": "pr", "action": payload.get("action"),
                "title": pr.get("title", ""), "user": actor}
    if kind in ("PullRequestReviewEvent", "PullRequestReviewCommentEvent"):
        pr = payload.get("pull_request", {})
        review = payload.get("review") or payload.get("comment") or {}
        return {"number": pr.get("number"), "event": "pr-review", "action": payload.get("action"),
                "title": pr.get("title", ""), "user": (review.get("user") or {}).get("login") or actor}
    return None


def verify() -> dict:
    """Run the rig's cheap instruments and return their receipts."""
    receipts = {}
    checks = [
        ("read-restore", ["sh", "RUN.sh"], Path("/root/workspace/repos/read-restore-two-way-door/plain/kit"), "RECEIPT_SHA256"),
        ("wasi-case-table", ["python3", "xcheck.py", "--cases"], Path("/root/workspace/repos/enforcement-evidence/kit/wasm"), "RESULT"),
        ("proto", ["python3", "-m", "pytest", "proto", "-q"], ROOT, "passed"),
    ]
    log_dir = ROOT / "bot" / "receipts"
    log_dir.mkdir(parents=True, exist_ok=True)
    for name, cmd, cwd, needle in checks:
        try:
            present = cwd.exists()
        except OSError:
            present = False
        if not present:
            receipts[name] = {"exit": None, "signal": "skipped (instrument not present on this host)"}
            continue
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300)
        (log_dir / f"{name}.log").write_text(out.stdout + out.stderr, encoding="utf-8")
        line = next((ln for ln in (out.stdout + out.stderr).splitlines() if needle in ln), "")
        receipts[name] = {"exit": out.returncode, "signal": line.strip()}
    return receipts


def render_markdown(digest: dict) -> str:
    lines = [
        f"# Backlog watch — {digest['generated_at']}",
        "",
        f"**{len(digest['changes'])} change(s)** across {digest['item_count']} tracked items.",
        "",
    ]
    for change in digest["changes"]:
        number = change["number"]
        url = f"https://github.com/{UPSTREAM}/issues/{number}"
        if change["type"] == "comments":
            lines.append(f"- [#{number}]({url}) comments {change['from']}→{change['to']} — **{change.get('user')}**: {change.get('preview','')}")
        elif change["type"] == "state":
            lines.append(f"- [#{number}]({url}) state {change['from']} → {change['to']}")
        elif change["type"] == "labels":
            lines.append(f"- [#{number}]({url}) labels {change['from']} → {change['to']}")
        elif change["type"] == "new":
            lines.append(f"- [#{number}]({url}) new in scope: {change.get('title','')}")
        elif change["type"] == "left_scope":
            lines.append(f"- [#{number}]({url}) left scope")
        elif change["type"] == "activity":
            lines.append(f"- [#{number}]({url}) {change.get('event')} {change.get('action')} — **{change.get('user')}** {change.get('preview','')}")
        else:
            lines.append(f"- [#{number}]({url}) updated {change.get('at','')}")
    if digest.get("receipts"):
        lines += ["", "## Rig receipts", ""]
        for name, receipt in digest["receipts"].items():
            lines.append(f"- `{name}` exit={receipt['exit']} — {receipt['signal']}")
    card_path = ROOT / "bot" / "receipts" / "latest-card.json"
    if card_path.exists():
        card = json.loads(card_path.read_text(encoding="utf-8"))
        mech = card.get("mechanisms", {})
        kern = card.get("kernel", {})
        lines += [
            "",
            "## Verification card",
            "",
            f"- 40/8 composition: **{mech.get('fired', 0)}/{mech.get('required', 40)} fired** (`{card.get('run_record', 'run-record.md')}`)",
            f"- Kernel: CEG **{'valid' if kern.get('ceg_valid') else 'INVALID'}**, decisions **{'valid' if kern.get('decisions_valid') else 'INVALID'}** ({kern.get('decision_count')} decisions / {kern.get('event_count')} events)",
            f"- Digest sha256: `{card.get('digest_sha256', '')[:16]}…`",
        ]
    lines += [
        "",
        "*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*",
        "",
        "@c0wb0yp0tat0",
    ]
    return "\n".join(lines)


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def load_state(path: Path) -> dict:
    if not path.exists():
        return {"items": {}, "issue_number": None, "seen_event_ids": [], "etag": None}
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def create_issue(body: str) -> int:
    out = subprocess.run(
        ["gh", "api", "repos/c0wb0yp0tat0/the-elephant/issues", "-X", "POST",
         "-f", "title=Backlog watch — human review", "-f", f"body={body}", "-f", "assignees[]=c0wb0yp0tat0"],
        capture_output=True, text=True, timeout=90,
    )
    if out.returncode != 0:
        raise RuntimeError(f"issue create failed: {out.stderr.strip()}")
    return json.loads(out.stdout)["number"]


def comment_issue(number: int, body: str) -> None:
    out = subprocess.run(
        ["gh", "api", f"repos/c0wb0yp0tat0/the-elephant/issues/{number}/comments", "-X", "POST", "-f", f"body={body}"],
        capture_output=True, text=True, timeout=90,
    )
    if out.returncode != 0:
        raise RuntimeError(f"issue comment failed: {out.stderr.strip()}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", type=Path, default=DEFAULT_STATE)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--baseline", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--no-issue", action="store_true")
    ap.add_argument("--dispatch-bench", action="store_true")
    ap.add_argument("--replay-events", type=Path, help="test hook: read events from a JSON file instead of the API")
    args = ap.parse_args()

    since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=14)).date().isoformat()
    state = load_state(args.state)
    previous_items = state.get("items", {})
    baseline = args.baseline or not previous_items
    baseline_at = state.get("baseline_at")
    if baseline or not baseline_at:
        baseline_at = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
        state["baseline_at"] = baseline_at
    watch_numbers = set(state.get("watch_numbers", [])) | set(TRACKED)
    if baseline:
        queries = [f"{q} updated:>={since}" for q in SEARCHES]
    else:
        queries = [f"{q} created:>={baseline_at}" for q in SEARCHES]
    search_nums = set()
    for query in queries:
        search_nums.update(search_numbers(query))
    scope = set(TRACKED) | watch_numbers | search_nums
    changes: list[dict] = []

    if args.dispatch_bench:
        subprocess.run(["gh", "workflow", "run", "full-seat-battery.yml", "--repo", "c0wb0yp0tat0/hermes-agent", "--ref", "main"], check=True, timeout=90)

    status, etag, events = conditional_events(state.get("etag"))
    if args.replay_events:
        events = json.loads(args.replay_events.read_text(encoding="utf-8"))
        status = 200
    seen = set(state.get("seen_event_ids", []))
    current_items = dict(previous_items)

    if baseline:
        current_items = snapshot(sorted(scope))
        for event in events:
            seen.add(event["id"])
    else:
        touched = {}
        for event in events:
            if event["id"] in seen:
                continue
            info = event_info(event)
            if info and info.get("number") in scope:
                touched[info["number"]] = info
        for event in events:
            seen.add(event["id"])

        # New search-scope items.
        for number in sorted(scope):
            key = str(number)
            if key not in current_items:
                current_items[key] = snapshot_issue(number)
                changes.append({"type": "new", "number": number, "title": current_items[key]["title"], "state": current_items[key]["state"]})

        # Items that moved: refresh their snapshot and diff.
        for number, info in touched.items():
            key = str(number)
            if key in current_items:
                fresh = snapshot_issue(number)
                before = {key: current_items[key]}
                after = {key: fresh}
                item_changes = diff(before, after)
                if item_changes:
                    changes.extend(item_changes)
                else:
                    changes.append({"type": "activity", "number": number, **info})
                current_items[key] = fresh
            else:
                current_items[key] = snapshot_issue(number)
                changes.append({"type": "new", "number": number, "title": current_items[key]["title"], "state": current_items[key]["state"]})

        # Search-scope items that left the rolling search are kept in state:
        # rolling search results must not create new/left_scope churn. Only
        # genuinely new items (created after the baseline) are added above.

    receipts = verify() if (baseline or changes) and args.verify else {}
    digest = {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "item_count": len(current_items),
        "tracked_count": len(TRACKED),
        "search_count": len(search_nums),
        "event_status": status,
        "changes": changes,
        "receipts": receipts,
        "baseline": baseline,
    }
    digest_sha = hashlib.sha256(json.dumps(digest, sort_keys=True).encode()).hexdigest()
    digest["sha256"] = digest_sha

    if baseline or changes:
        write_json(args.out / "latest.json", digest)
        if args.record:
            subprocess.run(
                [sys.executable, str(ROOT / "bot" / "record_digest.py"), str(args.out / "latest.json"), str(ROOT / "bot" / "receipts")],
                check=True, timeout=300,
            )
        body = render_markdown(digest)
        write_text(args.out / "latest.md", body)
        if not args.no_issue:
            if state.get("issue_number") is None:
                state["issue_number"] = create_issue(body)
            else:
                comment_issue(state["issue_number"], body)
        print(body)

    state["items"] = current_items
    state["watch_numbers"] = sorted(scope)
    state["baseline_at"] = baseline_at
    state["etag"] = etag or state.get("etag")
    state["seen_event_ids"] = sorted(seen)[-1000:]
    state["search_numbers"] = sorted(search_nums)
    state["last_digest"] = digest_sha
    save_state(args.state, state)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())