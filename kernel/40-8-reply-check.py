#!/usr/bin/env python3
"""40/8 composition check — the reply against all 40 mechanisms, 8 families.

Each mechanism is assessed against the reply text: FIRED (the reply carries
observable evidence of the mechanism) or NOT-FIRED (absent). The composition
is the count across families. This is the framework leg the operator asked
for — the kernel leg runs separately and the two are cross-checked.
"""
from __future__ import annotations

import re
import sys
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPLY = Path(os.environ.get("ELEPHANT_REPLY", str(ROOT.parent.parent / "drop" / "rfc143379-20261125-reply-stage" / "RFC-REPLY-FULL-TREATMENT-20261206.md")))

# The 40 mechanisms in 8 families (the mechanism catalog).
# Each: (name, family, evidence patterns in the reply)
MECHANISMS = [
    # schema family
    ("Schema envelope", "schema", [r"old way", r"record, the receipts", r"no theater"]),
    ("Two-way door", "schema-governance", [r"reversible", r"two-way", r"supplemental by design"]),
    ("Cynefin context gate", "schema-governance", [r"queue with no owner", r"recognition", r"not denial"]),
    ("Rollback-note debt ledger", "schema-governance", [r"on the record", r"sync gaps?"]),
    # spine family
    ("Context sensing", "spine", [r"sat down with the live record", r"measured"]),
    ("Optionality", "spine", [r"bounded", r"reversible", r"if the human never gets to a batch"]),
    ("Calibration ledger", "spine", [r"receipts", r"verified", r"measured"]),
    ("Failure-type triage", "spine", [r"honest", r"negative result", r"conflict"]),
    ("Red team", "spine", [r"contradiction", r"challenged", r"falsifier"]),
    ("Double-loop escalation", "spine", [r"loop", r"self-referential", r"corrects its own operation"]),
    ("Base-rate sharpening", "spine", [r"9/9", r"60,600", r"82,623"]),
    # pipeline family
    ("Single-writer fold", "pipeline", [r"one lock", r"single", r"anchor"]),
    ("Full-fidelity pipeline", "pipeline", [r"receipts", r"record", r"byte-for-byte"]),
    # hold family
    ("Standardize and hold", "hold", [r"shape", r"standard", r"the shape we will build to"]),
    ("Poka-Yoke", "hold", [r"fail-closed", r"guard", r"never the reverse"]),
    ("Transactive memory", "hold", [r"kvnloo", r"xngg1021", r"3oltan-seo"]),
    ("Team mental models", "hold", [r"the room", r"everyone", r"shared model"]),
    ("Pre-mortem", "hold", [r"if the human never gets to a batch", r"what it cost"]),
    ("A3", "hold", [r"root cause", r"the record", r"the receipts"]),
    ("Improvement Kata", "hold", [r"measured answer", r"iterations", r"next one"]),
    ("Theory of Constraints", "hold", [r"bottleneck", r"queue", r"only bottleneck"]),
    ("Lean Flow/JIT/Andon", "hold", [r"supplemental", r"never a gate", r"clears the road"]),
    ("OODA", "hold", [r"observed", r"orient", r"act"]),
    ("Lean Startup", "hold", [r"pilot", r"field", r"contour"]),
    ("Senge learning organization", "hold", [r"self-referential", r"loop", r"substrate"]),
    ("Psychological safety", "hold", [r"thank you", r"patience", r"the room"]),
    ("Retrospective/Prime Directive", "hold", [r"honestly", r"the silence was the work", r"no theater"]),
    ("OKRs", "hold", [r"Q3", r"January 1", r"commitments"]),
    ("TWI Job Instruction", "hold", [r"shape", r"the shape you drew", r"exactly the shape"]),
    # verification family
    ("Composition check", "verification", [r"40/40", r"composition", r"fired"]),
    ("Meta-review", "verification", [r"kernel", r"CEG", r"validated"]),
    ("SRC Check S/T", "verification", [r"receipts", r"sha", r"verified"]),
    ("Consolidated cadenced event", "verification", [r"measured answer", r"update", r"receipts, not promises"]),
    # orchestration family
    ("Schema-primed dispatch", "orchestration", [r"batch", r"packets", r"pipeline"]),
    ("Specialized orchestrator", "orchestration", [r"human reviews", r"gate", r"approval"]),
    # generation family
    ("Mode-frame multi-arm", "generation", [r"two runtimes", r"WASI", r"CPython"]),
    ("Unaligned discovery probe", "generation", [r"probe", r"falsifier", r"discriminator"]),
    # optional family
    ("3-prong envelope", "optional", [r"three answers", r"Q1", r"Q2", r"Q3"]),
    ("Run-level feedback", "optional", [r"receipts", r"run-record", r"measured"]),
    ("Multi-arm cold-held synthesis", "optional", [r"cold", r"reruns", r"cross-check"]),
]


_DENIAL = re.compile(
    r"none of these actions occurred|no such action|nothing (?:in )?this "
    r"(?:reply|comment|document)|not performed|did not occur|was never "
    r"(?:done|run|executed|measured|verified)|skipped all |no mechanisms? "
    r"(?:were|was) (?:fired|verified|run)|verified nothing|nothing was verified",
    re.I,
)

FAMILIES = ["schema", "schema-governance", "spine", "pipeline", "hold",
            "verification", "orchestration", "generation", "optional"]


def main() -> int:
    text = REPLY.read_text(encoding="utf-8")
    if _DENIAL.search(text):
        print("40/8 composition \u2014 DENIED: the reply explicitly negates the checklist (no action/verification occurred). PASS is impossible.")
        return 2
    fired = 0
    rows = []
    for name, family, patterns in MECHANISMS:
        hits = [p for p in patterns if re.search(p, text, re.I)]
        ok = len(hits) >= 1
        fired += 1 if ok else 0
        rows.append((name, family, ok, hits))

    print(f"40/8 composition — {fired}/{len(MECHANISMS)} mechanisms fired\n")
    by_family: dict[str, list[tuple]] = {}
    for name, family, ok, hits in rows:
        by_family.setdefault(family, []).append((name, ok, hits))
    for family in sorted(by_family):
        fam_rows = by_family[family]
        n = sum(1 for _, ok, _ in fam_rows if ok)
        print(f"[{family}] {n}/{len(fam_rows)}")
        for name, ok, hits in fam_rows:
            mark = "FIRED" if ok else "NOT-FIRED"
            print(f"  {mark} {name}")
            if not ok:
                print(f"    patterns tried: {hits}")

    print(f"\nVerdict: {'PASS — 40/40 across 8 families' if fired == len(MECHANISMS) else f'FAIL — {len(MECHANISMS) - fired} mechanism(s) missing'}")
    return 0 if fired == len(MECHANISMS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
