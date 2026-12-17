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
   - Remote/hosted paths, overlapping candidates and V4A updates are blocked.
   - Missing files and malformed arguments are left to the host.

2. ``apply_guard(strategy_name, matches, content, old_string)`` — the advisory /
   PR #54575 reference seam for callers studying or patching
   ``tools/fuzzy_match.py`` directly. Never used as sole write authorization
   for code.
"""
from __future__ import annotations

import logging
import os
import re
from typing import Any, Optional

from .fuzzy_guard_core import (
    SIMILARITY_STRATEGIES,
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


def _v4a_has_update(body: str) -> bool:
    # Hermes uses the last Begin before the first End; both are optional.
    has_update = False
    for line in body.split("\n"):
        if re.fullmatch(r"\*\*\*\s*End\s+Patch\s*", line):
            break
        if re.fullmatch(r"\*\*\*\s*Begin\s+Patch\s*", line):
            has_update = False
        elif re.match(r"\*\*\*\s*Update\s+File:", line):
            has_update = True
    return has_update


def _local_path(path, task_id):
    """Resolve the same local path as the host, or raise ValueError to block."""
    try:
        from terminal_backends.workspace_paths import _resolve_path_for_task, _terminal_env_type_for_task
        from terminal_backends.hosted_scope import hosted_scope
    except ModuleNotFoundError as exc:
        if exc.name == "terminal_backends" and os.path.isabs(path) and os.getenv("TERMINAL_ENV", "local") == "local":
            return path  # Standalone caller with an absolute local path.
        raise ValueError("Workspace resolver unavailable.") from exc
    except ImportError as exc:
        raise ValueError("Unsupported workspace resolver.") from exc
    try:
        if hosted_scope() is None and _terminal_env_type_for_task(task_id) == "local":
            return _resolve_path_for_task(path, task_id)
    except Exception as exc:
        raise ValueError("Cannot resolve target in the task workspace.") from exc
    raise ValueError("Cannot inspect a non-local workspace.")


def preflight_patch_call(
    tool_name: str = "", args: Optional[dict[str, Any]] = None, *, task_id: str = "default"
) -> Optional[dict[str, str]]:
    """Preflight a Hermes ``patch`` tool call at ``pre_tool_call`` time (Option 1).

    Return a block directive for unsafe matches or unsupported namespaces;
    return None to defer other tools, native argument/read errors, and safe
    matches to Hermes. Preflight is a snapshot, not a lock on the later write.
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
    patch_body = args.get("patch")
    if isinstance(patch_body, str) and patch_body.strip():
        mode = args.get("mode")
        if (path or old_string) and mode not in ("replace", "patch"):
            return None  # The host rejects mixed arguments without an explicit mode.
        if not (path or old_string) or mode == "patch":
            if _v4a_has_update(patch_body):
                return {"action": "block", "message": "[fuzzy-guard] V4A update hunks require replace-mode preflight."}
            _log_passthrough_once("v4a_patch", "V4A call without update hunks")
            return None

    if not isinstance(path, str) or not path or not isinstance(old_string, str) or not old_string:
        _log_passthrough_once(
            "unknown_shape",
            "patch call missing non-empty string path/old_string; passing through",
        )
        return None

    try:
        resolved = _local_path(path, task_id)
    except ValueError as exc:
        return {"action": "block", "message": f"[fuzzy-guard] {exc}"}
    try:
        with open(resolved, "r", encoding="utf-8-sig", errors="surrogateescape", newline="") as fh:
            content = fh.read()
    except (OSError, ValueError) as exc:
        _log_passthrough_once(
            "unreadable_file",
            f"cannot read target file ({type(exc).__name__}); passing through for native host error",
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

    # Hermes corrects escape drift before choosing a region. Never authorize
    # a whitespace match if the host would instead use a different anchor.
    new_string = args["new_string"] if isinstance(args.get("new_string"), str) else ""
    if "\\" in old_string:
        try:
            from tools.escape_drift_autocorrect import maybe_correct_escape_drift
            anchor, _, _ = maybe_correct_escape_drift(old_string, new_string, content)
        except (ImportError, ValueError):
            return {"action": "block", "message": "[fuzzy-guard] Cannot verify escaped anchor. Use exact text."}
        if anchor != old_string:
            return {"action": "block", "message": "[fuzzy-guard] Escape correction changes the anchor. Use exact text."}

    ws_matches, structural_mismatches = _find_whitespace_only_matches_checked(
        content, old_string, new_string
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
