"""Generation/sequence-checked concurrency primitives (probe).

Three small guards against "I acted on a stale view" bugs:

  * VersionedStore -- optimistic concurrency; a write based on a stale read
    (lost update) is refused with ``StaleGeneration``.
  * ToolRegistry -- a toolset snapshot taken at the start of a turn must still
    be current when a mutation is applied, else ``PhantomTool``.
  * AppendLog -- appends must arrive in exact sequence order, else ``Reorder``.
"""
from __future__ import annotations

import copy
import threading


class ConcurrencyError(Exception):
    """Base class for the three concurrency guards."""


class StaleGeneration(ConcurrencyError):
    pass


class PhantomTool(ConcurrencyError):
    pass


class Reorder(ConcurrencyError):
    pass


class VersionedStore:
    def __init__(self, data):
        self._data = copy.deepcopy(data)
        self._generation = 0
        self._lock = threading.Lock()

    def read(self):
        """Return ``(generation, data)`` for the current state."""
        with self._lock:
            return (self._generation, copy.deepcopy(self._data))

    def write(self, expected_generation, mutator):
        """Apply ``mutator(data) -> new_data`` only if generation still matches."""
        if isinstance(expected_generation, bool) or not isinstance(expected_generation, int):
            raise TypeError("expected_generation must be an int")
        with self._lock:
            if expected_generation != self._generation:
                raise StaleGeneration(
                    f"expected generation {expected_generation}, store is at {self._generation}"
                )
            stored = copy.deepcopy(mutator(copy.deepcopy(self._data)))
            snapshot = copy.deepcopy(stored)
            self._data = stored
            self._generation += 1
            return (self._generation, snapshot)


class ToolRegistry:
    def __init__(self, tools=None):
        self._tools = {} if tools is None else copy.deepcopy(dict(tools))
        self._generation = 0
        self._lock = threading.Lock()

    def snapshot(self):
        """Return ``(generation, tools)`` captured at the start of a turn."""
        with self._lock:
            return (self._generation, copy.deepcopy(self._tools))

    def apply(self, expected_generation, mutator):
        """Apply ``mutator(tools) -> new_tools`` only if the toolset is unchanged."""
        if isinstance(expected_generation, bool) or not isinstance(expected_generation, int):
            raise TypeError("expected_generation must be an int")
        with self._lock:
            if expected_generation != self._generation:
                raise PhantomTool(
                    f"toolset changed mid-turn (expected generation {expected_generation}, "
                    f"now {self._generation}); referenced tools may be phantom"
                )
            stored = copy.deepcopy(mutator(copy.deepcopy(self._tools)))
            snapshot = copy.deepcopy(stored)
            self._tools = stored
            self._generation += 1
            return (self._generation, snapshot)

    def register(self, name, tool):
        """Out-of-band change (simulates the toolset shifting mid-turn)."""
        with self._lock:
            candidate = dict(self._tools)
            candidate[name] = copy.deepcopy(tool)
            stored = copy.deepcopy(candidate)
            snapshot = copy.deepcopy(stored)
            self._tools = stored
            self._generation += 1
            return (self._generation, snapshot)

    def unregister(self, name):
        with self._lock:
            candidate = dict(self._tools)
            candidate.pop(name, None)
            stored = copy.deepcopy(candidate)
            snapshot = copy.deepcopy(stored)
            self._tools = stored
            self._generation += 1
            return (self._generation, snapshot)

    def tools(self):
        with self._lock:
            return copy.deepcopy(self._tools)


class AppendLog:
    def __init__(self, start=0):
        if isinstance(start, bool) or not isinstance(start, int):
            raise TypeError("start must be an int")
        self._entries = []
        self._next = start
        self._lock = threading.Lock()

    def append(self, sequence, record):
        """Append ``record`` at ``sequence``; refuse gaps, duplicates, reordering."""
        if isinstance(sequence, bool) or not isinstance(sequence, int):
            raise TypeError("sequence must be an int")
        with self._lock:
            if sequence != self._next:
                raise Reorder(f"expected sequence {self._next}, got {sequence}")
            stored = copy.deepcopy(record)
            self._entries.append((sequence, stored))
            self._next += 1
            return sequence

    def entries(self):
        with self._lock:
            return [(seq, copy.deepcopy(record)) for seq, record in self._entries]

    def records(self):
        with self._lock:
            return [copy.deepcopy(record) for _, record in self._entries]
