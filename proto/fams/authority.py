"""Append-only tombstones with origin authority (probe)."""
from __future__ import annotations

import json
from pathlib import Path


class RevokedWrite(Exception):
    pass


class Tombstones:
    def __init__(self, path: Path):
        self.path = Path(path)

    def revoke(self, ref: str, reason: str, origin: str) -> dict:
        row = {"ref": ref, "reason": reason, "origin": origin}
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, sort_keys=True) + "\n")
        return row

    def rows(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def is_revoked(self, ref: str) -> bool:
        return any(row["ref"] == ref for row in self.rows())

    def assert_writable(self, ref: str) -> None:
        if self.is_revoked(ref):
            raise RevokedWrite(f"{ref} is tombstoned; writes refused, reads still allowed")
