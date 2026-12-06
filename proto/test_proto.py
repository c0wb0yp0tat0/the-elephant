from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, "/root/workspace/repos/hermes-memory-chain/memory-chain")

from fams.authority import RevokedWrite, Tombstones  # noqa: E402
from fams.index import FailureIndex  # noqa: E402
from fams.retrieval import make_stub, read_budget, stub_matches  # noqa: E402
from fams.guard import PreActionGuard  # noqa: E402


def test_core_imports_only_stdlib():
    import ast
    allowed = {"__future__", "json", "pathlib", "sqlite3", "hashlib", "dataclasses"}
    for path in Path(__file__).parent.glob("fams/*.py"):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name.split(".")[0] in allowed, (path, alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    continue
                assert (node.module or "").split(".")[0] in allowed, (path, node.module)


def test_tombstone_refuses_write_but_reads_survive(tmp_path):
    store = tmp_path / "doc.md"
    store.write_text("fact\n", encoding="utf-8")
    tomb = Tombstones(tmp_path / "tombstones.jsonl")
    tomb.revoke("doc", "user revoked", "user")
    with pytest.raises(RevokedWrite):
        tomb.assert_writable("doc")
    assert store.read_text(encoding="utf-8") == "fact\n"
    assert tomb.rows()[0]["origin"] == "user"


def test_failure_index_search_is_budgeted():
    idx = FailureIndex()
    idx.add("parser crash on empty doc", "guard empty input", "kvnloo", "s1")
    idx.add("parser crash on null bytes", "strip nulls", "kvnloo", "s2")
    assert len(idx.search("parser", budget=1)) == 1
    assert idx.lookup("parser crash on empty doc")[0]["ref"] == "s1"


def test_budgeted_read_and_stub_roundtrip(tmp_path):
    p = tmp_path / "doc.md"
    p.write_text("abcdefghij", encoding="utf-8")
    first = read_budget(p, cursor=0, budget=4)
    assert first["text"] == "abcd" and first["next_cursor"] == 4
    second = read_budget(p, cursor=first["next_cursor"], budget=4)
    assert second["text"] == "efgh"
    stub = make_stub("doc", "abcdefghij")
    assert stub_matches("doc", "abcdefghij", stub)
    assert not stub_matches("doc", "tampered", stub)


def test_kvnloo_chain_core_is_a_dependency_not_a_fork():
    import chain_core
    assert chain_core.ENTRY_DELIMITER == "\n§\n"
    assert callable(chain_core.read_doc)


def test_guard_warns_on_prior_failure():
    idx = FailureIndex()
    idx.add("parser crash on empty doc", "guard empty input", "kvnloo", "s1")
    guard = PreActionGuard(idx, Tombstones(Path("/tmp/no-tombstones.jsonl")))
    decision = guard.check("parser crash on empty doc")
    assert decision.action == "warn"
    assert decision.matches[0]["fix"] == "guard empty input"


def test_guard_blocks_tombstoned_ref(tmp_path):
    idx = FailureIndex()
    tomb = Tombstones(tmp_path / "tombstones.jsonl")
    tomb.revoke("doc", "user revoked", "user")
    guard = PreActionGuard(idx, tomb)
    assert guard.check("anything", ref="doc").action == "block"


def test_revocation_survives_summary_reinsert(tmp_path):
    doc = tmp_path / "doc.md"
    doc.write_text("revoked fact\n", encoding="utf-8")
    tomb = Tombstones(tmp_path / "tombstones.jsonl")
    tomb.revoke("doc", "user revoked", "user")
    # a stale compaction summary tries to re-add the fact
    with pytest.raises(RevokedWrite):
        tomb.assert_writable("doc")
    assert doc.read_text(encoding="utf-8") == "revoked fact\n"


def test_cross_card_occurrences_share_one_failure():
    idx = FailureIndex()
    idx.add("parser crash", "guard empty input", "kvnloo", "card-1")
    idx.add("parser crash", "guard empty input", "kvnloo", "card-2")
    assert {row["ref"] for row in idx.lookup("parser crash")} == {"card-1", "card-2"}
