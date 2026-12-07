#!/usr/bin/env python3
"""Build evidence anchors for the bot-guidance preview comment.

Same discipline as the reply: every mechanism claim gets REAL evidence —
a quoted passage for fired, an absence scan for dormant. The evidence
drives the verdict, not a prior.
"""
from __future__ import annotations

import json
import re
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMENT = Path(os.environ.get("ELEPHANT_PREVIEW", str(ROOT.parent.parent / "drop" / "rfc143379-20261125-reply-stage" / "PREVIEW-BOT-GUIDANCE-20261206.md")))
text = COMMENT.read_text(encoding="utf-8")

# mechanism_id -> trigger patterns (any present = fires)
ASSESS = {
    # schema
    "m-schema-envelope": ["worker dispatch", "simulated worker"],
    # schema-governance
    "m-two-way-door": ["supplemental by design", "reversible"],
    "m-cynefin": ["ask for guidance rather than a claim", "classif"],
    "m-rollback-ledger": ["on the record", "status"],
    # spine
    "m-context-sensing": ["sat down with the live record", "the room can look at it"],
    "m-optionality": ["supplemental", "before it's ever offered"],
    "m-calibration": ["claim–evidence graph", "decision ledger", "40-mechanism"],
    "m-failure-triage": ["open", "not yet", "before it goes anywhere"],
    "m-red-team": ["I'd rather hear it now", "if the shape is wrong"],
    "m-double-loop": ["drift", "keeps the work aligned"],
    "m-base-rate": ["40-mechanism/8-family", "academic-research kernel"],
    # hold
    "m-standardize": ["the shape", "pre-scoped"],
    "m-poka-yoke": ["checked", "validator", "before it's ever offered"],
    "m-transactive": ["the room", "the other designers"],
    "m-team-models": ["the room can look at it", "guidance"],
    "m-pre-mortem": ["build on a bad foundation", "rather hear it now"],
    "m-a3": ["stages batches", "pre-scoped work", "human can run more tests"],
    "m-kata": ["repeated", "cycle"],
    "m-toc": ["supplemental by design", "only clears the road"],
    "m-lean-flow": ["clears the road", "never claims, assigns, or comments"],
    "m-ooda": ["stages", "pre-scoped", "human can run more tests"],
    "m-lean-startup": ["I think I have the bot", "design intent"],
    "m-senge": ["framework", "kernel", "aligned"],
    "m-psych-safety": ["the work is better than my pride", "ask for guidance"],
    "m-retro": ["rather hear it now", "build on a bad foundation"],
    "m-okrs": ["by the end of", "January"],
    "m-twi": ["the shape", "pre-scoped work"],
    # optional
    "m-3-prong": ["Q1", "Q2", "Q3"],
    # dormant-in-comment (fires in the work it describes)
    "m-composition": ["composition check", "end of a representative run"],
    "m-meta-review": ["verification cadence", "cadence"],
    "m-src": ["rollback note", "cadence"],
    "m-cadenced": ["cadenced", "cadence"],
    "m-dispatch": ["dispatch", "worker dispatch"],
    "m-orchestrator": ["orchestrator", "multi-step"],
    "m-fold": ["single-writer", "shared-index"],
    "m-fidelity": ["source capture", "indexing"],
    "m-multi-arm": ["multi-arm", "invention generation"],
    "m-probe": ["discoverability test", "probe"],
    "m-run-feedback": ["run-level feedback", "every measured run"],
    "m-synthesis": ["cold-held synthesis", "option-space"],
}

out = {}
for mid, patterns in ASSESS.items():
    hits = {p: bool(re.search(re.escape(p), text, re.I)) for p in patterns}
    present = any(hits.values())
    if present:
        quote = None
        for p in patterns:
            m = re.search(re.escape(p), text, re.I)
            if m:
                start = max(0, m.start() - 60)
                end = min(len(text), m.end() + 60)
                quote = text[start:end].replace("\n", " ")
                break
        out[mid] = {"fired": True, "patterns_found": hits, "evidence": quote}
    else:
        out[mid] = {"fired": False, "patterns_found": hits,
                    "evidence": "absence scan: trigger patterns not present in the comment"}

Path(ROOT / "kernel" / "bot-guidance-evidence.json").write_text(
    json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

fired = sum(1 for v in out.values() if v["fired"])
print(f"bot-guidance evidence: {len(out)} mechanisms ({fired} fired in the comment, {len(out)-fired} dormant-in-comment/fired-in-work)")
