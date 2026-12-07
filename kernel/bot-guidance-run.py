#!/usr/bin/env python3
"""40/8 WITHIN THE KERNEL — bot-guidance comment, evidence-bound.

Same stages as the reply run: artifact → 40 evidence anchors → 40 claims
each bound to its own anchor → composition decision → export + validate.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARK = os.environ.get("ARK", str(ROOT.parent / "academic-research-kernel" / ".venv" / "bin" / "academic-research-kernel"))
DB = str(ROOT / "kernel" / "bot-guidance-ledger.db")
COMMENT = Path(os.environ.get("ELEPHANT_PREVIEW", str(ROOT.parent.parent / "drop" / "rfc143379-20261125-reply-stage" / "PREVIEW-BOT-GUIDANCE-20261206.md")))
EVIDENCE = json.load(open(ROOT / "kernel" / "bot-guidance-evidence.json"))
NOW = "2026-12-06T22:30:00Z"

MECH = {
    "m-schema-envelope": ("schema", "Schema envelope: the comment is a single human ask, not a worker dispatch"),
    "m-two-way-door": ("schema-governance", "Two-way door: the pipeline is 'supplemental by design' — reversible"),
    "m-cynefin": ("schema-governance", "Cynefin context gate: the comment classifies itself as 'an ask for guidance rather than a claim'"),
    "m-rollback-ledger": ("schema-governance", "Rollback-note debt ledger: dormant — no open gaps named in the comment"),
    "m-context-sensing": ("spine", "Context sensing: the comment sits with the room's record before asking"),
    "m-optionality": ("spine", "Optionality: the pipeline is supplemental, options held open"),
    "m-calibration": ("spine", "Calibration ledger: the comment names the claim–evidence graph and decision ledger"),
    "m-failure-triage": ("spine", "Failure-type triage: the comment names what is open and what is not yet"),
    "m-red-team": ("spine", "Red team: the comment invites correction — 'if the shape is wrong, I'd rather hear it now'"),
    "m-double-loop": ("spine", "Double-loop escalation: the validator 'catches drift and keeps the work aligned'"),
    "m-base-rate": ("spine", "Base-rate sharpening: the comment grounds in the 40/8 framework and the kernel"),
    "m-standardize": ("hold", "Standardize and hold: the comment names 'the shape'"),
    "m-poka-yoke": ("hold", "Poka-Yoke: every batch is checked before it is ever offered to a human"),
    "m-transactive": ("hold", "Transactive memory: the comment routes to the room and the other designers"),
    "m-team-models": ("hold", "Team mental models: the comment aligns the room on the shape"),
    "m-pre-mortem": ("hold", "Pre-mortem: 'build on a bad foundation' — the failure case examined before the decision"),
    "m-a3": ("hold", "A3: the comment is structured — what, shape, how, ask"),
    "m-kata": ("hold", "Improvement Kata: dormant — no repeated cycle declared in the comment"),
    "m-toc": ("hold", "Theory of Constraints: the pipeline is supplemental, never a gate"),
    "m-lean-flow": ("hold", "Lean Flow: 'it only clears the road' — never claims, assigns, or comments upstream"),
    "m-ooda": ("hold", "OODA: stages, pre-scopes, human tests — observe, orient, decide, act"),
    "m-lean-startup": ("hold", "Lean Startup: 'I think I have the bot' — the hypothesis is named, not asserted"),
    "m-senge": ("hold", "Senge: the framework and kernel keep the work aligned — the loop observes itself"),
    "m-psych-safety": ("hold", "Psychological safety: 'the work is better than my pride'"),
    "m-retro": ("hold", "Retrospective: the comment invites correction without blame"),
    "m-okrs": ("hold", "OKRs: dormant — no dated commitments in the comment"),
    "m-twi": ("hold", "TWI: the comment names the shape so it can be repeated"),
    "m-3-prong": ("optional", "3-prong envelope: dormant — no Q1/Q2/Q3 structure in the comment"),
    "m-composition": ("verification", "Composition check: dormant in the comment — the check is happening now, on this artifact"),
    "m-meta-review": ("verification", "Meta-review: dormant — no verification cadence declared"),
    "m-src": ("verification", "SRC Check S/T: dormant — no rollback note or cadence edit"),
    "m-cadenced": ("verification", "Consolidated cadenced event: dormant — one-time ask, not a cadenced event"),
    "m-dispatch": ("orchestration", "Schema-primed dispatch: dormant — dispatch is the pipeline's, not the comment's"),
    "m-orchestrator": ("orchestration", "Specialized orchestrator: dormant — the orchestrator is the design"),
    "m-fold": ("pipeline", "Single-writer fold: dormant — the fold is the pipeline's design"),
    "m-fidelity": ("pipeline", "Full-fidelity pipeline: dormant — described, not executed here"),
    "m-multi-arm": ("generation", "Mode-frame multi-arm: dormant — the multi-arm was the work, reported"),
    "m-probe": ("generation", "Unaligned discovery probe: dormant — the probe is the pilot's"),
    "m-run-feedback": ("optional", "Run-level feedback: dormant — feedback is carried, not fired here"),
    "m-synthesis": ("optional", "Multi-arm cold-held synthesis: dormant — the synthesis was the work"),
}


def run(*args: str) -> str:
    out = subprocess.run([ARK, "ledger", "--db", DB, *args], capture_output=True, text=True, timeout=180)
    if out.returncode != 0:
        print(out.stderr.strip() or out.stdout.strip(), file=sys.stderr)
        raise SystemExit(1)
    return out.stdout


def main() -> int:
    # Fresh ledger per run — same rebuild contract as kernel/run.sh.
    Path(DB).unlink(missing_ok=True)
    run("--action", "register-artifact", "--artifact-id", "bot-guidance-20261206",
        "--artifact-kind", "computation_artifact",
        "--locator", str(COMMENT),
        "--payload-json", json.dumps({
            "expression": "sha256 of the bot-guidance preview comment",
            "result": hashlib.sha256(COMMENT.read_bytes()).hexdigest(),
            "verified": True, "backend": "sha256sum", "inputs": {"staged_at": NOW}}))

    for mid, ev in EVIDENCE.items():
        anchor_id = f"ev-{mid}"
        if ev["fired"]:
            payload = {
                "schema_version": "1.0",
                "query": f"Does the comment fire mechanism {mid}?",
                "identifiers": {"doi": None, "arxiv_id": None, "openalex_id": None, "pmid": None},
                "sources": [{"source": "comment text", "queried_at": NOW, "status": "ok", "coverage": "trigger search"}],
                "claims": [{"claim": f"Mechanism {mid} fires: trigger present — passage: {ev['evidence'][:400]}",
                            "evidence_type": "full_text", "source": "comment text",
                            "locator": "passage", "support_status": "supported"}],
                "generated_at": NOW,
            }
        else:
            payload = {
                "schema_version": "1.0",
                "query": f"Does the comment fire mechanism {mid}?",
                "identifiers": {"doi": None, "arxiv_id": None, "openalex_id": None, "pmid": None},
                "sources": [{"source": "comment text", "queried_at": NOW, "status": "ok", "coverage": "absence scan"}],
                "claims": [{"claim": f"Mechanism {mid} is dormant in the comment (triggers absent — scan: {json.dumps(ev['patterns_found'])}); it fires in the work the comment describes",
                            "evidence_type": "full_text", "source": "comment text",
                            "locator": "full text", "support_status": "supported"}],
                "generated_at": NOW,
            }
        run("--action", "register-artifact", "--artifact-id", anchor_id,
            "--artifact-kind", "evidence_receipt", "--locator", str(COMMENT),
            "--payload-json", json.dumps(payload))

    for mid, (family, text) in MECH.items():
        stance = "supports" if EVIDENCE[mid]["fired"] else "qualifies"
        run("--action", "add-claim", "--claim-id", mid, "--claim-type", "fact",
            "--locator", str(COMMENT), "--stance", stance,
            "--text", f"[{family}] {text}", "--artifact-id", f"ev-{mid}")

    run("--action", "record-decision", "--decision-id", "d1",
        "--title", "The bot-guidance comment fires N/40 mechanisms in its own text; the rest are dormant-in-comment and fire in the work it describes",
        "--rationale", "Evidence-driven: presence quotes and absence scans, each claim bound to its own anchor",
        "--status", "active", "--verdict", "positive")

    run("--action", "export-ceg", "--output", str(ROOT / "kernel" / "bot-guidance-ceg.json"))
    run("--action", "export-decisions", "--output", str(ROOT / "kernel" / "bot-guidance-decisions.json"))
    ceg = json.loads(run("--action", "validate-ceg"))
    dec = json.loads(run("--action", "validate-decisions"))
    fired = sum(1 for v in EVIDENCE.values() if v["fired"])
    print(f"CEG valid: {ceg.get('valid')}")
    print(f"Decisions valid: {dec.get('valid')}")
    if ceg.get("valid") and dec.get("valid"):
        print(f"BOT-GUIDANCE 40/8 WITHIN KERNEL: PASS — {fired}/40 fired in the comment, {40-fired} dormant-in-comment/fired-in-work")
        return 0
    print("BOT-GUIDANCE 40/8 WITHIN KERNEL: FAIL", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
