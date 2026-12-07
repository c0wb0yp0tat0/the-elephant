"""hermes_adapter — thin adapter wiring fuzzy_guard_core into the patch tool.

Per the Q2 workflow: the core is pure stdlib and host-free; this adapter is
the only file that knows about Hermes's patch internals. It mirrors the
integration point from PR #54575 (inside fuzzy_find_and_replace, after the
strategy match and before the replacement is applied).
"""
from __future__ import annotations

try:
    from .fuzzy_guard_core import guard_matches  # Hermes namespace loader (no sys.path insert)
except ImportError:  # pytest collects the package flat
    from fuzzy_guard_core import guard_matches


def apply_guard(strategy_name, matches, content, old_string):
    """The PR #54575 integration point, as a callable adapter.

    Returns the surviving matches. If the strategy is a similarity strategy
    and nothing survives the content floor, the caller must fall through to
    the no-match path (re-read + retry) instead of editing the wrong place.
    """
    return guard_matches(strategy_name, matches, content, old_string)
