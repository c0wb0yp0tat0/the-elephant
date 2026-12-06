[← map](../NAVIGATION.md) · [answer](../ANSWER.md) · [plan](../PLAN.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Optional instruments + generation — the elephant run (all required here)

## 20. 3-Prong Envelope (assumed / counter / blind)

| Question | Assumed path | Counter path | Blind path |
|---|---|---|---|
| Ownership | Drop the illusion; own the stack | Keep a courtesy queue upstream | A maintainer owner actually appears |
| Q1 | No new offers; #54572 stands | Reviews only, no offers | A triage/merge bot changes queue economics |
| Q2 | Plugin-first; `git am` at a pin; stdlib + thin adapters | Wait on the upstream queue | The host's plugin API shifts under us |
| Q3 | Stop label hunts; receipts stand | Receipts-only watch on the labels | Governance changes and an owner appears |

**Orthogonal option that surfaced:** the receipts-only watch — zero energy, but the labels and #143547 stay observable. Kept as Q3's blind-path instrument; it is not a commitment.

## 21. Run-Level Feedback (did the move help?)

| Attempt | Move | Helped? | Decision linked |
|---|---|---|---|
| 1 | Private repo + 40/8 with content from outside the named section | No — wrong scope | Scope = section 2 only |
| 2 | Re-scoped file, but a 40-row status list with an invented catalog | No — method as document | Canonical-source-first; execute, don't tabulate |
| 3 | Canonical 40/8 + real kernel, but Q&A-only scope and a single page | No — truncated the elephant; one page is not the repo | Full section 2; every document rendered |
| 4 | Full section 2 captured; all 40 fire; real kernel; whole repo rendered | Pending the gates | This run |

Outcome links to decision: attempts 1–3 are pruned in the kernel decision ledger with the reason recorded; attempt 4 is the active decision.

## 22. Multi-Arm Cold-Held Synthesis

Three framings were written independently before synthesis:

- **Upstream-contribution frame:** the elephant is a maintainer-throughput answer; the move is to stop adding to the queue.
- **Plugin-product frame:** the elephant is a roadmap-ownership answer; the move is stdlib + thin adapters with a can't-do list.
- **Community-governance frame:** the elephant is an absentee-ownership answer; the move is to stop spending energy where no owner exists.

**Synthesis:** all three are the same answer at different layers — stop feeding unowned queues, own the stack, keep receipts, and measure production relief for real people. **Outlier retained:** the "do nothing at all" arm (no answer, no repo) — rejected because the acknowledgment already promised a measured answer, but kept visible so the choice is not anchored.

## 25. Mode-Frame Multi-Arm (generation under varied frames)

The answer was drafted under three frames and compared:

- **Maintainer frame:** leads with the queue numbers, the cascades, and the courtesy queue.
- **Plugin-author frame:** leads with the pinned patch stack, the standalone repos, and the can't-do list.
- **Community-member frame:** leads with the absentee-governance evidence, the community tracker, and the closing wish.

Distinct useful mechanisms that emerged and were kept: the **can't-do list** (plugin-author frame), the **courtesy queue** (maintainer frame), the **receipts-only watch** (community frame), and **production relief as the success criterion** (community frame). No frame was adopted wholesale; the synthesis is the staged answer.

## 23. Unaligned Discovery Probe (cold reader)

A fresh subagent (tencent/hy4, no conversation context) was given only the repo path and asked for the exact scope boundary, the ownership stance, Q1/Q2/Q3, the closing wish, whether any outside-section material is present, and whether anything is public. **Result: oriented within budget (7 file reads + 1 grep, read-only; nothing modified).** Verbatim result:

> **(1) Exact scope / boundary:** "everything from "### 2. Naming the elephant in the room — a candid personal answer to your three backlog questions" through the end of xngg1021's comment 7442867660. Section 1 and the preamble are out." The captured source `kernel/evidence/section-2.md` literally starts at the `### 2.` heading and ends at the closing wish.
>
> **(2) Ownership stance:** "Drop any illusion of relying on upstream maintainers; take full ownership of our own stack. The measure is relief in production for real people, not movement in a 54,000-item backlog." Accepted as "the frame, not a footnote."
>
> **(3) Q1/Q2/Q3:** Q1 — Cherry-picks: NO new offers; unreviewed self-merges drive chain-reaction regressions; #54572 stands as-is. Q2 — Plugin-first: YES, 100%; decouple, pin + `git am`, pure-stdlib standalone repos with thin adapters; the can't-do list is the boundary. Q3 — Triage mislabels: don't waste energy; absentee governance, not a labeling-script bug. (Note: section 2 answers in Q3→Q1→Q2 order; the repo restates Q1/Q2/Q3 with identical content.)
>
> **(4) Closing wish / success criterion:** take it out of the issue queue into the real world; land cleanly in production; serve the offline community and practitioners — "Shipping dependable tools that actually serve real people matters infinitely more than waiting on a merge button in a 54,000-item backlog." Our measure: user relief and production landing, not upstream merge state.
>
> **(5) Outside material (section 1 / preamble):** No. Explicitly excluded everywhere; a repo-wide grep confirmed every "Section 1/preamble" occurrence is an exclusion declaration — no section-1/preamble prose present. The repo does contain other derived/supporting material (our ack comment, the chart, ANSWER/PLAN/analysis/kernel ledger/receipts), but none of it is section 1 or the preamble.
>
> **(6) Posted publicly or gated:** Gated / private, nothing posted. The only public items referenced are pre-existing and left as-is: the #54572 offer and the #54572/#72269 verification comments.
>
> **Files used:** README.md, index.html, ANSWER.md, NAVIGATION.md, PLAN.md, capture.md, kernel/evidence/section-2.md (+ one repo-wide content grep). 7 file reads + 1 grep.
>
> **Issues:** One `terminal` cd failed (stale scratch cwd); recovered with absolute paths. No impact. No files created or modified.

Probe verdict: **PASS** — a cold reader found the exact section 2 boundary, the ownership stance, all three answers, the closing wish, no outside-section material, and the gate.