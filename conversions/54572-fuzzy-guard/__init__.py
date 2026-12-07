"""fuzzy_guard - Hermes plugin entry point for the wrong-region patch guard.

The core (fuzzy_guard_core.py) is pure stdlib and host-free; the adapter
(hermes_adapter.py) is the only file that knows the patch-tool surface.
register(ctx) binds the adapter to the pre_tool_call hook: when a pending
patch call carries the fuzzy-path fields (strategy, matches, content,
old_string), the guard drops matches below the content floor before the tool
applies the edit. Without those fields the hook is a no-op - the guard never
blocks what it cannot inspect.
"""
from __future__ import annotations

from typing import Optional

try:
    from .hermes_adapter import apply_guard  # loaded as a plugin package
except ImportError:  # pragma: no cover - pytest collects the package flat
    from hermes_adapter import apply_guard


def on_pre_tool_call(tool_name: str = "", args: Optional[dict] = None, **_) -> Optional[dict]:
    """pre_tool_call consumer: content-floor the fuzzy path, if this call has one."""
    if not isinstance(args, dict):
        return None
    strategy = args.get("strategy")
    matches = args.get("matches")
    content = args.get("content")
    old_string = args.get("old_string")
    if strategy is None or matches is None or content is None or old_string is None:
        return None
    return {**args, "matches": apply_guard(strategy, matches, content, old_string)}


def register(ctx) -> None:
    ctx.register_hook("pre_tool_call", on_pre_tool_call)
