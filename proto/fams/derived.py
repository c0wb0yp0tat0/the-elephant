"""Derived-artifact revocation registry (probe).

When an authoritative source is tombstoned, every artifact derived from it
(summary, embedding, profile) becomes stale and must be flagged revoked --
while the rows themselves remain readable. Revocation here is a flag, not a
deletion: reads still return the rows, they just carry ``revoked=True``.
"""
from __future__ import annotations

KINDS = frozenset({"summary", "embedding", "profile"})


class DerivedRegistry:
    def __init__(self):
        self._rows = []

    def register(self, ref, kind, source_ref, **metadata):
        """Register one derived artifact tied to ``source_ref``."""
        if kind not in KINDS:
            raise ValueError(f"unknown derived kind {kind!r}; expected one of {sorted(KINDS)}")
        if any(r["ref"] == ref for r in self._rows):
            raise ValueError(f"derived ref {ref!r} is already registered")
        row = {"ref": ref, "kind": kind, "source_ref": source_ref, "revoked": False}
        row.update(metadata)
        self._rows.append(row)
        return dict(row)

    def sweep(self, source_ref):
        """Flag every derived row for ``source_ref`` revoked; return the count.

        Idempotent: a second sweep returns the same count (all rows for the
        source are now revoked) and does not delete anything.
        """
        affected = [r for r in self._rows if r["source_ref"] == source_ref]
        for r in affected:
            r["revoked"] = True
        return len(affected)

    def is_revoked(self, ref):
        """Revocation status of a derived ref (or, as a fallback, a source ref)."""
        for r in self._rows:
            if r["ref"] == ref:
                return bool(r["revoked"])
        matches = [r for r in self._rows if r["source_ref"] == ref]
        if matches:
            return any(r["revoked"] for r in matches)
        return False

    def rows(self):
        """All registered rows (with their ``revoked`` flags); reads survive sweep."""
        return [dict(r) for r in self._rows]

    def rows_for(self, source_ref):
        return [dict(r) for r in self._rows if r["source_ref"] == source_ref]
