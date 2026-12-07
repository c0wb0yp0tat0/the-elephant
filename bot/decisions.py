"""Canonical packet decision statuses and command mappings.

Single source of truth shared by bot/backlog_watch.py and bot/batch_prep.py.
"""
from __future__ import annotations

from enum import StrEnum


class PacketStatus(StrEnum):
    PREPARED = "prepared"
    APPROVED = "approved"
    STACK = "stack"
    HOLD = "hold"


PACKET_ACTION_TO_STATUS: dict[str, PacketStatus] = {
    "approve": PacketStatus.APPROVED,
    "stack": PacketStatus.STACK,
    "hold": PacketStatus.HOLD,
}

PACKET_ACTIONS: frozenset[str] = frozenset(PACKET_ACTION_TO_STATUS.keys())

DECIDED_STATUSES: frozenset[PacketStatus] = frozenset(
    {PacketStatus.APPROVED, PacketStatus.STACK, PacketStatus.HOLD}
)

_LEGACY_STATUS_ALIASES: dict[str, PacketStatus] = {
    "approve": PacketStatus.APPROVED,
}


def normalize_packet_status(status: str | None) -> str | None:
    """Normalize a raw or legacy packet status string to its canonical value."""
    if status is None:
        return None
    cleaned = str(status).strip().lower()
    if not cleaned:
        return None
    if cleaned in _LEGACY_STATUS_ALIASES:
        return _LEGACY_STATUS_ALIASES[cleaned].value
    try:
        return PacketStatus(cleaned).value
    except ValueError:
        return cleaned


def is_decided(status: str | None) -> bool:
    """True when status (canonical or legacy alias) represents a human decision."""
    return normalize_packet_status(status) in DECIDED_STATUSES
