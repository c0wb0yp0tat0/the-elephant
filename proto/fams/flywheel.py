"""Compounding flywheel & Hesiod Theorem engine (pure stdlib, DP2/DP3)."""
from __future__ import annotations

import contextlib
import threading

from .authority import Tombstones
from .derived import DerivedRegistry
from .guard import Decision, PreActionGuard
from .index import FailureIndex, dedup_signature, normalized_payload_signature, stack_signature


def _require_pos_int(name: str, value: int, *, minimum: int = 1) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def _is_finite(value: float) -> bool:
    return value == value and abs(value) != float("inf")


def _require_unit_prob(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not _is_finite(float(value)):
        raise ValueError(f"{name} must be a finite number")
    val = float(value)
    if val < 0.0 or val > 1.0:
        raise ValueError(f"{name} must be in [0, 1]")
    return val


class HesiodModel:
    """Exact closed-form equations of the Hesiod Theorem for compounding failure memory."""

    @staticmethod
    def fidelity(k: int) -> float:
        """Bare Hesiod compounding curve: F(k) = (k - 1) / (k + 1) for cycle k >= 1."""
        k = _require_pos_int("k", k, minimum=1)
        return (k - 1) / (k + 1)

    @staticmethod
    def stratified_fidelity(k: int, p_latch: float = 0.0, p_hot: float = 0.0) -> float:
        """Stratified Hesiod fidelity with bounded Latch (p_latch) and demand hot-set (p_hot)."""
        k = _require_pos_int("k", k, minimum=1)
        pl = _require_unit_prob("p_latch", p_latch)
        ph = _require_unit_prob("p_hot", p_hot)
        if pl + ph > 1.0 + 1e-12:
            raise ValueError("p_latch + p_hot must be <= 1.0")
        cold_tail = max(0.0, 1.0 - pl - ph)
        return 1.0 - 2.0 * cold_tail / (k + 1)

    @staticmethod
    def cycles_to_bar(tau: float, p_latch: float = 0.0, p_hot: float = 0.0) -> int:
        """Minimum knowledge cycle k >= 1 where stratified_fidelity(k, p_latch, p_hot) >= tau."""
        t = _require_unit_prob("tau", tau)
        if t <= 0.0 or t >= 1.0:
            raise ValueError("tau must be strictly between 0 and 1")
        pl = _require_unit_prob("p_latch", p_latch)
        ph = _require_unit_prob("p_hot", p_hot)
        if pl + ph > 1.0 + 1e-12:
            raise ValueError("p_latch + p_hot must be <= 1.0")
        if HesiodModel.stratified_fidelity(1, pl, ph) >= t:
            return 1
        cold_tail = max(0.0, 1.0 - pl - ph)
        lo = 1
        hi = max(2, int(2.0 * cold_tail / (1.0 - t)) + 2)
        while HesiodModel.stratified_fidelity(hi, pl, ph) < t:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if HesiodModel.stratified_fidelity(mid, pl, ph) >= t:
                hi = mid
            else:
                lo = mid + 1
        return lo

    @staticmethod
    def complement_tell(
        reserved_count: int,
        universe_size: int,
        max_fraction: float = 0.25,
    ) -> dict[str, float | bool]:
        """Anti-cheating bound: rejects degenerate wholesale reservation."""
        _require_pos_int("reserved_count", reserved_count, minimum=0)
        _require_pos_int("universe_size", universe_size, minimum=1)
        mf = _require_unit_prob("max_fraction", max_fraction)
        if reserved_count > universe_size:
            raise ValueError("reserved_count cannot exceed universe_size")
        reserved_fraction = reserved_count / universe_size
        cold_tail_fraction = 1.0 - reserved_fraction
        ok = (reserved_fraction <= mf) and (cold_tail_fraction > 0.0)
        return {
            "ok": ok,
            "reserved_fraction": reserved_fraction,
            "cold_tail_fraction": cold_tail_fraction,
            "max_fraction": mf,
        }

    @staticmethod
    def bleed_stop_threshold(arrival_rate: float, base_throughput: float, eta: float) -> float:
        """Minimum rho * F_eff(k) required for net backlog rate dN/dt < 0."""
        for name, val in (("arrival_rate", arrival_rate), ("base_throughput", base_throughput), ("eta", eta)):
            if isinstance(val, bool) or not isinstance(val, (int, float)) or not _is_finite(float(val)) or val <= 0.0:
                raise ValueError(f"{name} must be a positive finite number")
        if eta >= 1.0:
            raise ValueError("eta must be in (0, 1)")
        if base_throughput >= arrival_rate:
            return 0.0
        return (1.0 - base_throughput / arrival_rate) / eta

    @staticmethod
    def net_backlog_rate(
        k: int,
        arrival_rate: float,
        base_throughput: float,
        eta: float,
        rho: float,
        p_latch: float = 0.0,
        p_hot: float = 0.0,
    ) -> float:
        """Net backlog growth rate dN/dt at cycle k (< 0 means backlog drains; > 0 means bleed)."""
        r = _require_unit_prob("rho", rho)
        HesiodModel.bleed_stop_threshold(arrival_rate, base_throughput, eta)
        f_eff = HesiodModel.stratified_fidelity(k, p_latch=p_latch, p_hot=p_hot)
        denom = 1.0 - eta * r * f_eff
        effective_throughput = base_throughput / denom
        return arrival_rate - effective_throughput


class Latch:
    """Bounded small+old reservation with an honest two-way door (release prevents re-latch)."""

    def __init__(self, small_chars: int = 200, age_threshold: int = 5, cap: int = 32):
        self.small_chars = _require_pos_int("small_chars", small_chars, minimum=1)
        self.age_threshold = _require_pos_int("age_threshold", age_threshold, minimum=1)
        self.cap = _require_pos_int("cap", cap, minimum=1)
        self._lock = threading.RLock()
        self._observed: dict[str, tuple[int, int]] = {}
        self._reserved: dict[str, dict[str, int]] = {}
        self._released: set[str] = set()

    def observe(self, key: str, text: str, cycle: int) -> None:
        if not isinstance(key, str) or not key:
            raise ValueError("key must be a non-empty str")
        if not isinstance(text, str):
            raise TypeError("text must be a str")
        cycle = _require_pos_int("cycle", cycle, minimum=0)
        with self._lock:
            if key not in self._observed:
                self._observed[key] = (len(text), cycle)

    def reserve(self, current_cycle: int) -> int:
        current_cycle = _require_pos_int("current_cycle", current_cycle, minimum=0)
        with self._lock:
            room = max(0, self.cap - len(self._reserved))
            added = 0
            for key, (text_len, first_cycle) in self._observed.items():
                if added >= room:
                    break
                if key in self._reserved or key in self._released:
                    continue
                age = current_cycle - first_cycle
                if text_len <= self.small_chars and age >= self.age_threshold:
                    self._reserved[key] = {"text_len": text_len, "age": age, "latched_cycle": current_cycle}
                    added += 1
            return added

    def release(self, key: str) -> bool:
        with self._lock:
            self._released.add(key)
            return self._reserved.pop(key, None) is not None

    def is_latched(self, key: str) -> bool:
        with self._lock:
            return key in self._reserved

    def guard_eviction(self, key: str) -> tuple[bool, str]:
        with self._lock:
            if key in self._reserved:
                return False, f"REFUSED: {key} is latched (small+old reservation) — release first"
            return True, f"allowed: {key} is evictable"

    def observed_keys(self) -> list[str]:
        with self._lock:
            return list(self._observed.keys())

    def status(self) -> dict:
        with self._lock:
            return {
                "active": len(self._reserved),
                "cap": self.cap,
                "released": len(self._released),
                "latched_keys": sorted(self._reserved.keys()),
            }


class FlywheelEngine:
    """Composed compounding flywheel over FailureIndex, Tombstones, PreActionGuard, and Latch."""

    def __init__(
        self,
        index: FailureIndex,
        tombstones: Tombstones,
        *,
        derived: DerivedRegistry | None = None,
        latch: Latch | None = None,
        enable_dedup: bool = True,
        enable_veto: bool = True,
        enable_latch: bool = True,
    ):
        self.index = index
        self.tombstones = tombstones
        self.derived = derived
        self.guard = PreActionGuard(index, tombstones, derived=derived)
        self.latch = latch if latch is not None else Latch()
        self.enable_dedup = enable_dedup
        self.enable_veto = enable_veto
        self.enable_latch = enable_latch
        self._lock = threading.RLock()
        self._cycle = 0
        self._admitted = 0
        self._rejected_dedup = 0
        self._rejected_veto = 0
        self._lookups = 0
        self._recognitions = 0
        self._extra_suppressed = 0

    def _authorities(self) -> list[Tombstones]:
        authorities: dict[str, Tombstones] = {str(self.tombstones.path.resolve()): self.tombstones}
        if self.derived is not None and self.derived.authority is not None:
            authorities.setdefault(str(self.derived.authority.path.resolve()), self.derived.authority)
        return [authorities[k] for k in sorted(authorities)]

    def _ancestors_union(self, pairs: list[tuple[Tombstones, object]], ref: str) -> tuple[set[str], set[str]]:
        """Fixpoint ancestor closure across EVERY configured authority's derived table.

        A single store's walk misses cross-store chains (ancestry rows in one
        store, tombstone in another); the union fixpoint walks every store from
        every newly discovered ancestor until no new refs appear.
        """
        seen = {ref}
        swept: set[str] = set()
        queue = [ref]
        while queue:
            current = queue.pop()
            for auth, db in pairs:
                if db is not None:
                    rows = auth.ancestors_in(db, current)
                else:
                    with auth.transaction() as tx:
                        rows = auth.ancestors_in(tx, current)
                for name, sw in rows:
                    if sw:
                        swept.add(name)
                    if name not in seen:
                        seen.add(name)
                        queue.append(name)
        return seen, swept

    def _revoked_union(self, ref: str, tx_pairs: list[tuple[Tombstones, object]] | None = None) -> bool:
        pairs = tx_pairs if tx_pairs is not None else [(a, None) for a in self._authorities()]
        ancestry, swept = self._ancestors_union(pairs, ref)
        tombs: set[str] = set()
        for auth, _ in pairs:
            tombs |= {row["ref"] for row in auth.rows()}
        if any(a in tombs or a in swept for a in ancestry):
            return True
        if self.derived is not None and self.derived.authority is None and self.derived.is_revoked(ref):
            return True
        return False

    def _is_revoked(self, ref: str) -> bool:
        return self._revoked_union(ref)

    def _is_revoked_in_txs(self, tx_pairs: list[tuple[Tombstones, object]], ref: str) -> bool:
        return self._revoked_union(ref, tx_pairs)

    def advance_cycle(self) -> int:
        with self._lock:
            self._cycle += 1
            if self.enable_latch:
                if self.enable_veto:
                    for key in self.latch.observed_keys():
                        if self._is_revoked(key):
                            self.latch.release(key)
                self.latch.reserve(self._cycle)
            return self._cycle

    def admit(
        self,
        signature: str,
        fix: str,
        owner: str,
        ref: str,
        *,
        cycle: int | None = None,
    ) -> dict:
        for field_name, value in (("signature", signature), ("fix", fix), ("owner", owner), ("ref", ref)):
            if not isinstance(value, str):
                raise TypeError(f"{field_name} must be a str")
        if not ref:
            raise ValueError("ref must be a non-empty str")
        with self._lock:
            c = self._cycle if cycle is None else _require_pos_int("cycle", cycle, minimum=0)
            dkey = dedup_signature(signature)
            if self.enable_veto:
                with contextlib.ExitStack() as stack:
                    tx_pairs = [(auth, stack.enter_context(auth.transaction())) for auth in self._authorities()]
                    if self._is_revoked_in_txs(tx_pairs, ref):
                        self._rejected_veto += 1
                        return {"admitted": False, "gate": "veto", "reason": f"ref {ref} is tombstoned/revoked"}
                    if self.enable_dedup:
                        # Atomic check-and-insert at the shared index: two engines with
                        # different authorities cannot both pass the duplicate check.
                        existing = self.index.add_if_unique(signature, fix, owner, ref)
                        if existing is not None:
                            if self._is_revoked_in_txs(tx_pairs, existing["ref"]):
                                # Prior card is revoked: this admit is a repair. Record the
                                # fresh card alongside; two same-instant repairs can both
                                # land, which is accepted (both repair a dead card).
                                self.index.add(signature, fix, owner, ref)
                            else:
                                self._rejected_dedup += 1
                                return {
                                    "admitted": False,
                                    "gate": "dedup",
                                    "reason": f"duplicate signature already recorded at {existing['ref']}",
                                    "existing_ref": existing["ref"],
                                }
                    else:
                        self.index.add(signature, fix, owner, ref)
            else:
                if self.enable_dedup:
                    prior = self.index.add_if_unique(signature, fix, owner, ref)
                    if prior is not None:
                        self._rejected_dedup += 1
                        return {
                            "admitted": False,
                            "gate": "dedup",
                            "reason": f"duplicate signature already recorded at {prior['ref']}",
                            "existing_ref": prior["ref"],
                        }
                else:
                    self.index.add(signature, fix, owner, ref)
            self._admitted += 1
            if self.enable_latch:
                self.latch.observe(ref, signature, c)
            return {"admitted": True, "gate": "ok", "dedup_key": dkey}

    def check(self, signature: str, ref: str | None = None) -> Decision:
        with self._lock:
            self._lookups += 1
            dkey = dedup_signature(signature)
            if self.enable_veto:
                if ref and self._is_revoked(ref):
                    return self.guard.check(signature, ref=ref)
                suppressed_keys: set[tuple[str | None, str | None]] = set()

                def _is_excluded(rec: dict) -> bool:
                    r = rec.get("ref")
                    if isinstance(r, str) and self._is_revoked(r):
                        suppressed_keys.add((rec.get("signature"), r))
                        return True
                    return False

                norm_matches = self.index.lookup_dedup_key(dkey, budget=3, is_excluded=_is_excluded)
                if norm_matches:
                    self._extra_suppressed += len(suppressed_keys)
                    self._recognitions += 1
                    return Decision("warn", "prior failure", norm_matches)
                guard_suppressed: set[tuple[str | None, str | None]] = set()
                decision = self.guard.check(signature, ref=ref, _suppressed_out=guard_suppressed)
                self._extra_suppressed += len(suppressed_keys - guard_suppressed)
            else:
                matches = (
                    self.index.lookup(signature)
                    or self.index.lookup_dedup_key(dkey, budget=3)
                    or self.index.search(signature, budget=3)
                )
                decision = Decision("warn", "prior failure", matches) if matches else Decision("allow", "no prior failure", [])
            if decision.action == "warn":
                self._recognitions += 1
            return decision

    def metrics(self) -> dict:
        with self._lock:
            guard_stats = self.guard.stats()
            return {
                "cycles": self._cycle,
                "admitted": self._admitted,
                "rejected_dedup": self._rejected_dedup,
                "rejected_veto": self._rejected_veto,
                "lookups": self._lookups,
                "recognitions": self._recognitions,
                "recognition_rate": (self._recognitions / self._lookups) if self._lookups else 0.0,
                "revoked_matches_suppressed": guard_stats["revoked_matches_suppressed"] + self._extra_suppressed,
                "latch": self.latch.status(),
            }
