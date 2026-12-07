"""Pre-action failure-origin guard (probe)."""
from __future__ import annotations

from dataclasses import dataclass, field

from .authority import Tombstones
from .index import FailureIndex


@dataclass
class Decision:
    action: str  # allow | warn | block
    reason: str
    matches: list = field(default_factory=list)


class PreActionGuard:
    def __init__(self, index: FailureIndex, tombstones: Tombstones):
        self.index = index
        self.tombstones = tombstones

    def check(self, signature: str, ref: str | None = None) -> Decision:
        if ref and self.tombstones.is_revoked(ref):
            return Decision("block", "tombstoned", [])
        matches = self.index.lookup(signature) or self.index.search(signature, budget=3)
        if matches:
            return Decision("warn", "prior failure", matches)
        return Decision("allow", "no prior failure", [])
