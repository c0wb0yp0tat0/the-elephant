"""hermes_adapter — Hermes host adapter for fuzzy-guard.

Two distinct seams live here:

1. ``preflight_patch_call(tool_name, args)`` — the live Hermes ``pre_tool_call``
   hook seam. At ``pre_tool_call`` time, Hermes passes only the raw tool
   parameters (for ``patch``: replace-mode ``{path, old_string, new_string,
   replace_all?}`` or V4A-mode ``{patch}``), never internal ``fuzzy_match.py``
   strategy state. Hermes's directive evaluator only honors
   ``{"action": "block", "message": "<non-empty>"}``, ``"approve"``, or
   ``"modify"``. This preflight blocks non-exact or ambiguous replace-mode
   ``patch`` calls before Hermes's fuzzy fallback can run (deliberately
   rejecting whitespace-drift fuzzy edits at the hook boundary because a
   character-ratio floor cannot safely authorize code edits), and explicitly
   passes through V4A multi-file patches, non-``patch`` tools, and unreadable
   or missing files so the host emits its native errors.

2. ``apply_guard(strategy_name, matches, content, old_string)`` — the
   standalone PR #54575 in-core seam for callers patching ``tools/fuzzy_match.py``
   directly (after a similarity strategy matches and before replacement is
   applied).
"""
from __future__ import annotations

import os
from typing import Any, Optional

from .fuzzy_guard_core import guard_matches


def preflight_patch_call(
    tool_name: str = "", args: Optional[dict[str, Any]] = None
) -> Optional[dict[str, str]]:
    """Preflight a Hermes ``patch`` tool call at ``pre_tool_call`` time.

    Returns ``{"action": "block", "message": ...}`` when a replace-mode
    ``patch`` call would either miss exact match (and therefore fall into
    Hermes's fuzzy fallback, issue #54572) or match ambiguously with
    ``replace_all`` false. Returns ``None`` to allow the call through:
    - for any tool other than ``patch``,
    - for non-dict ``args``,
    - for V4A multi-file ``patch`` calls (explicitly not preflighted here),
    - when ``path``/``old_string`` are missing or the target file cannot be
      read as UTF-8 (so Hermes's ``patch`` tool emits its native error),
    - when ``old_string`` has a valid exact match (``count == 1``, or
      ``count >= 1`` when ``replace_all`` is truthy).
    """
    if tool_name != "patch" or not isinstance(args, dict):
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
            return None

    if not has_replace_fields:
        return None

    resolved = os.path.expanduser(path)
    try:
        with open(resolved, "r", encoding="utf-8") as fh:
            content = fh.read()
    except (OSError, UnicodeDecodeError):
        return None

    count = content.count(old_string)
    replace_all = bool(args.get("replace_all"))

    if count == 0:
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string has no exact "
                "match in file (would enter fuzzy fallback, issue #54572). "
                "Re-read the file and pass an exact unique old_string."
            ),
        }

    if not replace_all and count > 1:
        return {
            "action": "block",
            "message": (
                f"[fuzzy-guard] Blocked patch on {path}: old_string matched "
                f"{count} locations (exact unique span required when replace_all "
                "is false). Include more surrounding context."
            ),
        }

    return None


def apply_guard(strategy_name, matches, content, old_string):
    """The PR #54575 in-core integration seam for ``tools/fuzzy_match.py``.

    Returns the surviving matches under ``FUZZY_CONTENT_FLOOR``. If the
    strategy is a similarity strategy and nothing survives the content floor,
    the caller falls through to the no-match path instead of editing the wrong
    region. This is distinct from ``preflight_patch_call`` (which runs at the
    ``pre_tool_call`` plugin hook boundary).
    """
    return guard_matches(strategy_name, matches, content, old_string)
