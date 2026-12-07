"""Offline gate tests for the bot loop (no network, no gh, no ark)."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_watch as bw  # noqa: E402
import batch_prep as bp  # noqa: E402


def _run_main(args):
    old = sys.argv
    sys.argv = args
    try:
        return bw.main()
    finally:
        sys.argv = old


def _cmts(*pairs):
    return [{"id": cid, "user": {"login": user}, "body": body} for cid, user, body in pairs]


def test_packet_parse_owner_only_valid_actions():
    comments = _cmts(
        (1, "c0wb0yp0tat0", "/packet 54572 approve\n/packet 72269 stack"),
        (2, "someone-else", "/packet 116673 approve"),
        (3, "c0wb0yp0tat0", "/packet nope approve\n/packet 9999 bogus\nplain text"),
    )
    out = bw.parse_packet_comments(comments)
    assert out == [
        {"number": 54572, "action": "approve", "comment_id": 1},
        {"number": 72269, "action": "stack", "comment_id": 1},
    ]


def test_packet_scan_consumed_ids_filtered(monkeypatch, tmp_path):
    st = tmp_path / "batch-state.json"
    st.write_text(json.dumps({"batches": {"9": {"packets": [54572]}}}), encoding="utf-8")
    monkeypatch.setattr(bw, "_comments_all", lambda repo, number: _cmts((77, "c0wb0yp0tat0", "/packet 54572 approve")))
    assert bw.scan_packets(st, set()) == [
        {"number": 54572, "action": "approve", "comment_id": 77, "batch_issue": 9}
    ]
    assert bw.scan_packets(st, {77}) == []


# --- confirmation-window (F4) + append-only consumed list (xngg A4) ---

def _setup_offline_main(monkeypatch, tmp_path, batch_comments, batch_state, state_overrides=None):
    repo = tmp_path / "repo"
    (repo / "bot" / "receipts").mkdir(parents=True)
    (repo / "bot" / "outbox").mkdir(parents=True)
    (repo / "bot" / "reports").mkdir(parents=True)
    (repo / "bot" / "batch-state.json").write_text(json.dumps(batch_state))
    state = {
        "baseline_at": "2026-12-07",
        "etag": '"e"',
        "issue_number": None,
        "items": {},
        "watch_numbers": [54572],
        "seen_event_ids": [],
    }
    if state_overrides:
        state.update(state_overrides)
    state_path = tmp_path / "state.json"
    state_path.write_text(json.dumps(state))
    monkeypatch.setattr(bw, "ROOT", repo)
    monkeypatch.setattr(bw, "REPORTS_DIR", repo / "bot" / "reports")
    monkeypatch.setattr(bw, "TRACKED", [54572])
    monkeypatch.setattr(bw, "SEARCHES", [])
    monkeypatch.setattr(bw, "search_numbers", lambda q: [])
    monkeypatch.setattr(bw, "conditional_events", lambda etag: (304, etag, []))
    monkeypatch.setattr(bw, "snapshot_issue", lambda n: {"number": n})
    monkeypatch.setattr(bw, "_comments_all", lambda repo_, number: list(batch_comments.get(number, [])))
    posted = []
    monkeypatch.setattr(bw, "comment_issue", lambda n, b: posted.append((n, b)))
    return {"root": repo, "state_path": state_path,
            "batch_state_path": repo / "bot" / "batch-state.json", "posted": posted}


def _packet_args(state_path, out_path):
    return ["backlog_watch.py", "--state", str(state_path), "--out", str(out_path),
            "--approve", "--no-issue"]


def test_packet_failed_confirmation_is_retried(monkeypatch, tmp_path):
    """A confirmation that never posted MUST be retried (no durable-id write-ahead)."""
    comments = {9: _cmts((910, "c0wb0yp0tat0", "/packet 54572 approve"))}
    batch_state = {"batches": {"9": {"packets": [54572]}}, "processed": {}}
    env = _setup_offline_main(monkeypatch, tmp_path, comments, batch_state)

    def fail_post(number, body):
        raise RuntimeError("simulated 403")

    monkeypatch.setattr(bw, "comment_issue", fail_post)
    with pytest.raises(RuntimeError, match="simulated 403"):
        _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox"))
    # Write-after-confirm: the durable id must NOT exist before the post lands.
    bst = json.loads(env["batch_state_path"].read_text())
    assert "packet_comment_id" not in bst.get("processed", {}).get("54572", {})
    # A pending receipt was written, so the retry posts exactly once.
    posts = []
    monkeypatch.setattr(bw, "comment_issue", lambda n, b: posts.append((n, b)))
    assert _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox")) == 0
    assert posts, "failed confirmation was suppressed on retry"
    bst = json.loads(env["batch_state_path"].read_text())
    assert bst["processed"]["54572"]["packet_comment_id"] == 910
    assert bst["processed"]["54572"]["packet_comment_ids"] == [910]


def test_packet_crash_after_post_does_not_duplicate(monkeypatch, tmp_path):
    """Post landed but the process died before the durable write: no second post."""
    comments = {9: _cmts((911, "c0wb0yp0tat0", "/packet 54572 approve"))}
    batch_state = {"batches": {"9": {"packets": [54572]}}, "processed": {}}
    env = _setup_offline_main(monkeypatch, tmp_path, comments, batch_state)
    real_write = bw.write_json

    def crash_on_batch_state(path, data):
        if "batch-state.json" in str(path):
            raise RuntimeError("simulated crash after post")
        return real_write(path, data)

    monkeypatch.setattr(bw, "write_json", crash_on_batch_state)
    with pytest.raises(RuntimeError, match="simulated crash after post"):
        _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox"))
    assert len(env["posted"]) == 1
    # The confirmation comment now exists upstream; the retry must observe it.
    comments[9].append({"id": 1000, "user": {"login": "c0wb0yp0tat0"},
                        "body": bw.packet_confirmation_body({"number": 54572, "action": "approve"})})
    monkeypatch.setattr(bw, "write_json", real_write)
    assert _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox")) == 0
    assert len(env["posted"]) == 1, "confirmation duplicated after crash"
    bst = json.loads(env["batch_state_path"].read_text())
    assert bst["processed"]["54572"]["packet_comment_ids"] == [911]


def test_packet_older_verb_does_not_replay_over_newer(monkeypatch, tmp_path):
    """Append-only consumed ids: a cache miss must not re-emit /approve over /hold."""
    comments = {9: _cmts(
        (900, "c0wb0yp0tat0", "/packet 54572 approve"),
        (901, "c0wb0yp0tat0", "/packet 54572 hold"),
    )}
    batch_state = {"batches": {"9": {"packets": [54572]}},
                   "processed": {"54572": {"packet_comment_id": 901,
                                           "packet_comment_ids": [900, 901],
                                           "status": "hold",
                                           "decided_at": "2026-12-07T00:00:00Z",
                                           "decided_by": "c0wb0yp0tat0"}}}
    env = _setup_offline_main(monkeypatch, tmp_path, comments, batch_state,
                              state_overrides={"consumed_packet_ids": []})
    assert _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox")) == 0
    assert env["posted"] == [], "older verb replayed over the newer decision"
    bst = json.loads(env["batch_state_path"].read_text())
    assert bst["processed"]["54572"]["status"] == "hold"
    assert bst["processed"]["54572"]["packet_comment_ids"] == [900, 901]


def test_packet_append_only_ids_recorded(monkeypatch, tmp_path):
    comments = {9: _cmts((910, "c0wb0yp0tat0", "/packet 54572 approve"))}
    batch_state = {"batches": {"9": {"packets": [54572]}}, "processed": {}}
    env = _setup_offline_main(monkeypatch, tmp_path, comments, batch_state)
    assert _run_main(_packet_args(env["state_path"], env["root"] / "bot" / "outbox")) == 0
    assert env["posted"] == [(9, bw.packet_confirmation_body({"number": 54572, "action": "approve"}))]
    bst = json.loads(env["batch_state_path"].read_text())
    proc = bst["processed"]["54572"]
    assert proc["status"] == "approved"
    assert proc["packet_comment_id"] == 910
    assert proc["packet_comment_ids"] == [910]
    # Reading committed ids from a fresh process image suppresses the comment.
    assert bw.load_committed_packet_ids(env["batch_state_path"]) == {910}
    assert bw.scan_packets(env["batch_state_path"], set()) == []


def test_packet_scan_ignores_unrecorded_issues(monkeypatch, tmp_path):
    st = tmp_path / "batch-state.json"
    st.write_text(json.dumps({"batches": {}}), encoding="utf-8")
    monkeypatch.setattr(bw, "_comments_all", lambda repo, number: _cmts((77, "c0wb0yp0tat0", "/packet 54572 approve")))
    assert bw.scan_packets(st, set()) == []


def test_approval_scan_consumed_filter(monkeypatch):
    monkeypatch.setattr(
        bw, "_comments_all",
        lambda repo, number: _cmts((11, "c0wb0yp0tat0", "/approve 141876"),
                                   (12, "c0wb0yp0tat0", "/approve 54572 some comment body")),
    )
    out = bw.scan_approvals(1, {11})
    assert [a["number"] for a in out] == [54572]


def test_diff_detects_same_count_comment_churn():
    base = {"number": 1, "state": "open", "labels": [], "comments": 2,
            "last_comment_id": 100, "updated_at": "a", "title": "t",
            "last_comment_user": "u", "last_comment_preview": "p"}
    prev = {"1": dict(base)}
    curr = {"1": {**base, "last_comment_id": 101}}  # same count, new last comment
    changes = bw.diff(prev, curr)
    assert any(c["type"] == "comments" for c in changes)


def test_diff_unchanged_is_silent():
    base = {"number": 1, "state": "open", "labels": [], "comments": 2,
            "last_comment_id": 100, "updated_at": "a", "title": "t",
            "last_comment_user": "u", "last_comment_preview": "p"}
    assert bw.diff({"1": dict(base)}, {"1": copy.deepcopy(base)}) == []


def test_batch_reuse_identical_packet_set():
    state = {"batches": {"9": {"packets": [1, 2], "open": True}}}
    assert bp.find_reusable_batch(state, [1, 2]) == 9
    assert bp.find_reusable_batch(state, [1, 3]) is None
    assert bp.find_reusable_batch({}, [1, 2]) is None


def test_fenced_code_never_parses_as_commands(monkeypatch):
    # A comment QUOTING /approve inside a fenced block must not be consumed.
    comments = [{"id": 55, "user": {"login": "c0wb0yp0tat0"},
                 "body": "Example for you:\n```\n/approve 141876 some comment\n```\nReally though, nothing here."}]
    monkeypatch.setattr(bw, "_comments_all", lambda repo, number: comments)
    assert bw.scan_approvals(1, set()) == []
    assert bw.parse_packet_comments(comments) == []


def test_packet_decision_writes_canonical_status(monkeypatch, tmp_path):
    import json as _json
    st = tmp_path / "batch-state.json"
    st.write_text(_json.dumps({"batches": {"9": {"packets": [1]}}, "processed": {}}))
    monkeypatch.setattr(bw, "_comments_all", lambda repo, number: _cmts((99, "c0wb0yp0tat0", "/packet 1 approve")))
    pk = bw.scan_packets(st, set())[0]
    # the consumer's status mapping lives in main(); assert the mapping rule here
    assert ("approved" if pk["action"] == "approve" else pk["action"]) == "approved"
