"""hermes_adapter — Hermes host adapter for fuzzy-guard (Option 1).

Two distinct seams live here:

1. ``preflight_patch_call(tool_name, args)`` — the live Hermes ``pre_tool_call``
   hook seam implementing **Option 1** (re-read file + structure-preserving
   preflight). At ``pre_tool_call`` time, Hermes passes only the raw tool
   parameters (for ``patch``: replace-mode ``{path, old_string, new_string,
   replace_all?}`` or V4A-mode ``{patch}``), never internal ``fuzzy_match.py``
   strategy state. Hermes's directive evaluator only honors
   ``{"action": "block", "message": "<non-empty>"}``, ``"approve"``, or
   ``"modify"``.

   Preflight policy for replace-mode ``patch`` calls:
   - Fast O(N) C-level exact match check (``content.count(old_string)``):
     - ``replace_all=True`` and ``count >= 1`` -> allow (``None``).
     - ``replace_all=False`` and ``count == 1`` -> allow (``None``).
     - ``replace_all=False`` and ``count > 1`` -> block.
   - When ``count == 0``: O(N) line-level structure-preserving whitespace-only
     check (``find_whitespace_only_matches``):
     - Unique match (or ``>= 1`` with ``replace_all=True`` and zero structurally
       mismatched stripped collisions) -> allow (``None``) so legitimate
       indentation/whitespace-only drift still applies via Hermes's ``patch``.
     - Zero matches, structural indentation mismatch, or ambiguous matches
       (``> 1`` with ``replace_all=False``) -> block with
       ``{"action": "block", "message": ...}``.
   - Pass-throughs (returning ``None``):
     - Non-``patch`` tools (silent pass-through).
     - V4A ``patch`` calls (``patch`` key), unknown/incomplete ``patch`` shapes,
       and unreadable/missing/non-UTF-8 files -> pass through and log once per
       reason so Hermes emits its native behavior/errors without log spam.

2. ``apply_guard(strategy_name, matches, content, old_string)`` — the advisory /
   PR #54575 reference seam for callers studying or patching
   ``tools/fuzzy_match.py`` directly. Never used as sole write authorization
   for code.
"""
from __future__ import annotations

import logging
import os
from typing import Any, Optional

from .fuzzy_guard_core import (
    _find_whitespace_only_matches_checked,
    find_whitespace_only_matches,
    guard_matches,
)

logger = logging.getLogger(__name__)

_LOGGED_PASSTHROUGH_REASONS: set[str] = set()


def _log_passthrough_once(reason: str, detail: str) -> None:
    """Emit an INFO log at most once per pass-through reason."""
    if reason not in _LOGGED_PASSTHROUGH_REASONS:
        _LOGGED_PASSTHROUGH_REASONS.add(reason)
        logger.info("[fuzzy-guard] pass-through (%s): %s", reason, detail)


def _reset_passthrough_log_state() -> None:
    """Reset the log-once guard (for deterministic tests)."""
    _LOGGED_PASSTHROUGH_REASONS.clear()


def preflight_patch_call(
    tool_name: str = "", args: Optional[dict[str, Any]] = None
) -> Optional[dict[str, str]]:
    """Preflight a Hermes ``patch`` tool call at ``pre_tool_call`` time (Option 1).

    Returns ``{"action": "block", "message": ...}`` when a replace-mode
    ``patch`` call has neither a valid exact match nor a valid structure-preserving
    whitespace-only match (or matches ambiguously with ``replace_all`` false).
    Returns ``None`` to allow the call through:
    - for any tool other than ``patch``,
    - for V4A multi-file ``patch`` calls (logged once),
    - for non-dict or unknown/incomplete ``patch`` arg shapes (logged once),
    - when the target file cannot be read as UTF-8 (logged once, so Hermes's
      ``patch`` tool emits its native error),
    - when ``old_string`` has a valid exact match (``count == 1``, or
      ``count >= 1`` when ``replace_all`` is truthy),
    - when ``count == 0`` and ``old_string`` has a unique structure-preserving
      whitespace-only match (or ``>= 1`` with ``replace_all`` truthy and no
      structurally-mismatched stripped collisions).
    """
    if tool_name != "patch":
        return None

    if not isinstance(args, dict):
        _log_passthrough_once(
            "unknown_shape",
            f"non-dict patch args ({type(args).__name__}); passing through",
        )
        return None

    path = args.get("path")
    old_string = args.get("old_string")
    has_replace_fields = (
        isinstance(path, str) and bool(path)
        and isinstance(old_string, str) and bool(old_string)
    )

    # V4A mode (multi-file '*** Begin Patch' diffs) is explicitly passed through:
    # this preflight only inspects single-file replace-mode patch calls.
    patch_body = args.get("patch")
    if isinstance(patch_body, str) and patch_body.strip():
        if not has_replace_fields or args.get("mode") == "patch":
            _log_passthrough_once(
                "v4a_patch",
                "V4A multi-file patch call is not preflighted by fuzzy-guard; passing through",
            )
            return None

    if not has_replace_fields:
        _log_passthrough_once(
            "unknown_shape",
            "patch call missing non-empty string path/old_string; passing through",
        )
        return None

    resolved = os.path.expanduser(path)
    try:
        with open(resolved, "r", encoding="utf-8", newline="") as fh:
            content = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        _log_passthrough_once(
            "unreadable_file",
            f"cannot read target file as UTF-8 ({type(exc).__name__}); passing through for native host error",
        )
        return None

    count = content.count(old_string)
    replace_all = bool(args.get("replace_all"))

    if count == 1:
        return None

    if count > 1:
        if replace_all:
            return None
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string matched "
                f"{count} locations (exact unique span required when replace_all "
                "is false). Include more surrounding context."
            ),
        }

    # count == 0: check O(N) strictly structure-preserving whitespace-only match.
    ws_matches, structural_mismatches = _find_whitespace_only_matches_checked(
        content, old_string
    )
    if not ws_matches:
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string has no exact "
                "or structure-preserving whitespace-only match in file (would enter "
                "fuzzy fallback, issue #54572). Re-read the file and pass an exact "
                "unique old_string."
            ),
        }

    if structural_mismatches > 0:
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string matched "
                f"{structural_mismatches} additional location(s) with differing "
                "indentation structure. Re-read the file and pass an exact unique "
                "old_string."
            ),
        }

    if not replace_all and len(ws_matches) > 1:
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string matched "
                f"{len(ws_matches)} whitespace-only locations (unique match "
                "required when replace_all is false). Include more surrounding context."
            ),
        }

    return None


def apply_guard(strategy_name, matches, content, old_string):
    """Advisory / PR #54575 reference seam for ``tools/fuzzy_match.py``.

    Never used as sole write authorization for code; distinct from
    ``preflight_patch_call`` (which runs at the ``pre_tool_call`` hook boundary).
    """
    return guard_matches(strategy_name, matches, content, old_string)


__all__ = [
    "_reset_passthrough_log_state",
    "apply_guard",
    "find_whitespace_only_matches",
    "logger",
    "preflight_patch_call",
]
