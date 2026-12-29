"""Pre-action failure-origin guard (probe)."""
from __future__ import annotations

import threading
from dataclasses import dataclass, field

from .authority import Tombstones, union_revoked
from .derived import DerivedRegistry
from .index import FailureIndex


@dataclass
class Decision:
    action: str  # allow | warn | block
    reason: str
    matches: list = field(default_factory=list)


class PreActionGuard:
    def __init__(
        self,
        index: FailureIndex,
        tombstones: Tombstones,
        derived: DerivedRegistry | None = None,
    ):
        self.index = index
        self.tombstones = tombstones
        self.derived = derived
        self._lock = threading.RLock()
        self._stats = {
            "checks": 0,
            "allows": 0,
            "warns": 0,
            "blocks": 0,
            "revoked_matches_suppressed": 0,
        }

    def _authority_pairs(self) -> list:
        pairs: dict[str, Tombstones] = {str(self.tombstones.path.resolve()): self.tombstones}
        if self.derived is not None and self.derived.authority is not None:
            pairs.setdefault(str(self.derived.authority.path.resolve()), self.derived.authority)
        return [(pairs[k], None) for k in sorted(pairs)]

    def _is_revoked(self, ref: str) -> bool:
        edges: dict = {}
        mem_revoked: frozenset = frozenset()
        if self.derived is not None and self.derived.authority is None:
            edges, mem_revoked = self.derived.standalone_state()
        return union_revoked(self._authority_pairs(), ref, extra_edges=edges, extra_revoked=mem_revoked)

    def check(
        self,
        signature: str,
        ref: str | None = None,
        *,
        _suppressed_out: set[tuple[str | None, str | None]] | None = None,
    ) -> Decision:
        with self._lock:
            self._stats["checks"] += 1
            if ref and self._is_revoked(ref):
                self._stats["blocks"] += 1
                return Decision("block", "tombstoned", [])

            suppressed_keys: set[tuple[str | None, str | None]] = set()

            def _is_excluded(match: dict) -> bool:
                match_ref = match.get("ref")
                if isinstance(match_ref, str) and self._is_revoked(match_ref):
                    suppressed_keys.add((match.get("signature"), match_ref))
                    return True
                return False

            lookup_raw = self.index.lookup(signature)
            matches = [m for m in lookup_raw if not _is_excluded(m)]

            if not matches:
                matches = self.index.search(signature, budget=3, is_excluded=_is_excluded)

            if not matches:
                matches = self.index.lookup_stack_key(signature, budget=3, is_excluded=_is_excluded)

            if _suppressed_out is not None:
                _suppressed_out.update(suppressed_keys)
            self._stats["revoked_matches_suppressed"] += len(suppressed_keys)
            if matches:
                self._stats["warns"] += 1
                return Decision("warn", "prior failure", matches)
            self._stats["allows"] += 1
            return Decision("allow", "no prior failure", [])

    def stats(self) -> dict[str, int]:
        with self._lock:
            return dict(self._stats)

