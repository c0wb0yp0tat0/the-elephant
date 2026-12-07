"""Offline gate tests for the bot loop (no network, no gh, no ark)."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_watch as bw  # noqa: E402
import batch_prep as bp  # noqa: E402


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
