"""Host callback line for doc writes (probe).

The plugin's current adapter routes doc writes through the host store engine.
This probe shows the callback shape that would let the fresh core write docs
without importing the host runtime.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable


class ThreatBlocked(Exception):
    pass


class ScannerMissing(Exception):
    pass


@dataclass
class Host:
    atomic_write_text: Callable[[Path, str], None]
    scan_for_threats: Callable[[str], list[str]] | None = None
    first_threat_message: Callable[[str, list[str]], str] | None = None
    host_feature_enabled: Callable[[str], bool] | None = None


def write_doc(host: Host, path: Path, content: str, *, allow_unscanned: bool = False) -> None:
    if host.scan_for_threats is None:
        if not allow_unscanned:
            raise ScannerMissing("no threat scanner registered; refusing to persist unscanned text")
    else:
        threats = host.scan_for_threats(content)
        if threats:
            message = host.first_threat_message(content, threats) if host.first_threat_message else ", ".join(threats)
            raise ThreatBlocked(message)
    host.atomic_write_text(Path(path), content)
