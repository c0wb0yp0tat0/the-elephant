"""fuzzy-guard — Hermes plugin entry point for replace-mode patch preflight.

``register(ctx)`` binds ``on_pre_tool_call`` to Hermes's ``pre_tool_call``
hook. For replace-mode ``patch`` calls (``path`` + ``old_string``), the hook
verifies on disk that ``old_string`` has an exact unique match (or at least
one exact match when ``replace_all`` is true) and returns Hermes's real veto
directive ``{"action": "block", "message": ...}`` before Hermes's fuzzy
fallback (issue #54572) can run. V4A multi-file ``patch`` calls, non-``patch``
tools, and missing/unreadable files pass through untouched.
"""
from __future__ import annotations

from typing import Any, Optional

from .hermes_adapter import apply_guard, preflight_patch_call

__all__ = ["apply_guard", "on_pre_tool_call", "preflight_patch_call", "register"]


def on_pre_tool_call(
    tool_name: str = "", args: Optional[dict[str, Any]] = None, **_
) -> Optional[dict[str, str]]:
    """pre_tool_call consumer: exact-unique preflight for replace-mode patch."""
    return preflight_patch_call(tool_name=tool_name, args=args)


def register(ctx) -> None:
    ctx.register_hook("pre_tool_call", on_pre_tool_call)
