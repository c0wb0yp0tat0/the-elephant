"""Pre-action failure-origin guard (probe)."""
from __future__ import annotations

from contextlib import ExitStack, contextmanager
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

    @contextmanager
    def revocations(self, *, writing=False):
        """One lazy view per decision. Lock stores in the same order as admission."""
        with self._lock, ExitStack() as stack:
            # Keep reusable connections, not a writer reservation across callbacks.
            primary = self.tombstones.path.resolve()
            other = None
            stores = [self.tombstones]
            opened = {}
            stamps, tombs = None, set()

            def revoked(ref):
                nonlocal other, stores, stamps, tombs
                edges, memory = {}, frozenset()
                if self.derived is not None:
                    if self.derived.authority is None:
                        edges, memory = self.derived.standalone_state()
                    elif other is not self.derived.authority:
                        other = self.derived.authority
                        by_path = {other.path.resolve(): other, primary: self.tombstones}
                        stores = [by_path[k] for k in sorted(by_path)]
                pairs = []
                try:
                    for a in stores:
                        db = opened.get(a)
                        if db is None:
                            if not writing and not a.store_exists():
                                continue
                            db = opened[a] = stack.enter_context(a.transaction())
                        elif not db.in_transaction:
                            db.execute("BEGIN IMMEDIATE")
                        pairs.append((a, db))
                    # Tombstones are append-only and protected by the same transactions.
                    current = tuple((a, a.path.stat().st_size if a.path.exists() else None) for a, _ in pairs)
                    if current != stamps:
                        tombs = {r["ref"] for a, _ in pairs for r in a.rows()}
                        stamps = current
                    return union_revoked(pairs, ref, extra_edges=edges, extra_revoked=memory, tombs=tombs)
                finally:
                    if not writing:
                        for _, db in reversed(pairs):
                            db.commit()

            yield revoked

    def check(
        self,
        signature: str,
        ref: str | None = None,
        *,
        _suppressed_out: set[tuple[str | None, str | None]] | None = None,
    ) -> Decision:
        with self.revocations() as revoked:
            return self._check(signature, ref, revoked, _suppressed_out)

    def _check(self, signature, ref, revoked, _suppressed_out=None):
        with self._lock:
            self._stats["checks"] += 1
            if ref and revoked(ref):
                self._stats["blocks"] += 1
                return Decision("block", "tombstoned", [])

            suppressed_keys: set[tuple[str | None, str | None]] = set()

            def _is_excluded(match: dict) -> bool:
                match_ref = match.get("ref")
                if isinstance(match_ref, str) and revoked(match_ref):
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

