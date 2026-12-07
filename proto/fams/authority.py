"""Append-only tombstones with origin authority (probe)."""
from __future__ import annotations

import json
import threading
from pathlib import Path

_LOCK = threading.Lock()


class RevokedWrite(Exception):
    pass


class Tombstones:
    def __init__(self, path: Path):
        self.path = Path(path)

    def revoke(self, ref: str, reason: str, origin: str) -> dict:
        row = {"ref": ref, "reason": reason, "origin": origin}
        with _LOCK:
            # A newline-less torn tail must not swallow the new revocation:
            # ensure the file ends with a line break before appending.
            if self.path.exists():
                tail = self.path.read_bytes()
                if tail and not tail.endswith(b"\n"):
                    with self.path.open("ab") as fh:
                        fh.write(b"\n")
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row, sort_keys=True) + "\n")
        return row

    def rows(self) -> list[dict]:
        if not self.path.exists():
            return []
        out = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                # A truncated/corrupt tail line must not brick every prior
                # revocation: skip the bad line, keep the rest.
                continue
        return out

    def is_revoked(self, ref: str) -> bool:
        return any(row["ref"] == ref for row in self.rows())

    def assert_writable(self, ref: str) -> None:
        if self.is_revoked(ref):
            raise RevokedWrite(f"{ref} is tombstoned; writes refused, reads still allowed")
