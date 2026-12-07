[← map](../NAVIGATION.md) · [strategy](../STRATEGY.md) · [stack](../STACK.md) · [rig](../RIG.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Optional instruments + generation — the strategy run (all required here)

## 20. 3-Prong Envelope (assumed / counter / blind)

| Track | Assumed path | Counter path | Blind path |
|---|---|---|---|
| A — core floor | #141876 + seam merges | Upstream stalls; local pin + `git am` | Seam drifts under us; pinned SHAs + CI catch it |
| B — plugin | Core/adapter split holds; CI + install land | Plugin stays a side path | Host API changes; adapter is thin and tested |
| C — fresh repo | DP1–DP3 + indexed schema + adapters | Keep everything in the plugin | Store choice wrong; benchmark before commit |
| D — field/bench | Contour + fleet + replay confirm | Corpus unavailable; stage from sessions | Windows gaps widen; gaps stay named, never pooled |

**Orthogonal options that surfaced:** the receipts-only watch on upstream labels (zero energy, observable), and the local pin + `git am` stack (field relief without upstream). Both are kept; neither is a commitment beyond its evidence.

## 21. Run-Level Feedback (did the move help?)

| Attempt | Move | Helped? | Decision linked |
|---|---|---|---|
| 1 | Private repo + 40/8 with content from outside the named section | No — wrong scope | Scope = section 2 only |
| 2 | 40-row status list with an invented catalog | No — method as document | Canonical-source-first |
| 3 | Canonical 40/8 + real kernel, Q&A-only scope, single page | No — truncated the elephant; one page is not the repo | Full section 2; every document rendered |
| 4 | Full section 2 + real kernel + whole repo rendered | Partial — right source, still comment-shaped | Strategy must be real work |
| 5 | A separate "bigger elephant" surface | No — the called-out elephant is the big one | No separate bigger elephant |
| 6 | Whole section 2 understood as the elephant | Partial — right elephant, still comment-first | Real strategy + stack |
| 7 | Rig-grounded strategy + stack plan + verification pack | Pending the gates | This run |

Outcome links to decision: attempts 1–3 and 5 are pruned in the kernel decision ledger; attempt 7 is the active decision.

## 22. Multi-Arm Cold-Held Synthesis

Three framings were written independently before synthesis:

- **Core-floor frame:** the elephant is a safety problem; the move is the small PR + seam.
- **Plugin-product frame:** the elephant is a distribution problem; the move is the catalog route + thin adapters.
- **Substrate frame:** the elephant is a state/authority problem; the move is the indexed, revocable, harness-neutral store.

**Synthesis:** all three are needed and they are not rivals — the floor protects everyone, the plugin reaches users now, and the fresh repo carries the heavy substrate. **Outlier retained:** "wait for upstream" — rejected as a schedule, kept as a courtesy queue.

## 25. Mode-Frame Multi-Arm (generation under varied frames)

The stack was drafted under three frames and compared:

- **Axiomatic Design frame:** lower-triangular DP1–DP5; DP1–DP3 pure stdlib, DP4–DP5 thin wiring.
- **Harness frame:** one core, many adapters (Hermes, CLI, MCP, CI, WASI); the `Host` callback line is the contract.
- **Adversarial frame:** fail-closed writes, `UNSCANNED_NOOP` opt-in, pre-action guard, tombstones, stale-mutant falsifier.

Distinct useful mechanisms that emerged and were kept: the **lower-triangular import rule** (Axiomatic frame), the **Host callback line** (harness frame), the **pre-action guard + tombstones** (adversarial frame), and **pre-registration** (all three). No frame was adopted wholesale; the synthesis is `STACK.md`.

## 23. Unaligned Discovery Probe (cold reader)

A fresh subagent (tencent/hy4, no conversation context) was given only the repo path and asked for the strategy, the stack, the real receipts, the boundary, and whether the comment is the deliverable. **Result: oriented within budget (4 tool rounds, ~10 file reads + one verification batch, read-only; nothing modified).** Verbatim result:

> **(1) Strategy — tracks and why:** close the RFC small, harden the plugin route, build a harness-neutral substrate that makes failure memory enforceable and revocation durable, then let the comment write itself from receipts. Track A — safety floor in core (#141876 + #121 + #118 seam), because the flat buffer cannot carry ledgers/tombstones and the queue cannot absorb heavy layers (3,483 tool/memory PRs, 15.7% merged). Track B — plugin route as bridge (kvnloo/hermes-memory-chain port/v0.1, pure-stdlib chain_core.py + thin hermes_adapter.py). Track C — the fresh repo: indexed schema, failure-origin/cross-card wall ledgers (#115–#116), origin-authority planes, enforced tombstones, pre-action guards. Track D — field and bench: 3oltan-seo contour, fleet, WASI bench, 46-session replay, ACES to the knee.
>
> **(2) Stack — DP1–DP5 + layout:** lower-triangular cut, DP1–DP3 pure stdlib, DP4–DP5 thin host wiring. DP1 RootLock/storage; DP2 Origin+Tombstone; DP3 PureStub/retrieval; DP4 CompactionHook/pre-action guard; DP5 ThinGlue adapters (hermes/cli/mcp/wasi/ci). Proposed layout core/, adapters/, schema/, tests/, bench/, receipts/, docs/. Verification stack: pre-registration, cold checkout, stale-mutant falsifier, cross-runtime 7/7 case table, fleet matrix with named gaps, independent judge, kernel lineage/CEG/decision ledgers, 40/8.
>
> **(3) Real receipts present:** read-restore envelope 3ff6aee4… GREEN-GREEN-GREEN-RED; read-restore 4-arm 9e45b168… ALL PASS / 4fa0d60a… UNCHANGED / 14,480 bits; K-recency f4b47c10… RECEIPT MATCH, verdict FAIL, 13,200 rows; E8 0/8 leaks + 82 passed, store 34973b36…; pin 34/34 at 1d3048d82d; plugin 47 passed + validate ok:true warnings:[]; kernel doctor ok, 24 MCP tools, 26 schemas; WASI wasi-ok + case table 7/7 under WasmEdge and Node; kernel/receipts.json with 22 full digests; historical fleet/WASI/whole-lab/enforcement/compression records.
>
> **(4) Is the public comment the deliverable?** No — downstream and word-gated. Phase 5 is "the comment — written from the receipts, staged, word-gated." The deliverable is the strategy/stack/substrate; ANSWER.md is a staged @xngg1021 Q1/Q2/Q3 draft, unposted.
>
> **(5) Surface boundary:** "The RFC closes on the RFC. The 3oltan-seo pilot is separate. This repo is the strategy and stack for the fresh harness-neutral substrate." Public surfaces move only on the maintainer's word; no private repo names in public comments; no secrets in receipts.
>
> **Files used:** README.md, STRATEGY.md, STACK.md, RIG.md, ANSWER.md, NAVIGATION.md, kernel/receipts.json; spot-verified verification/{e8-battery-receipts.json, pin-34-reverify.json, plugin-validate.json, kernel-doctor.json, k-recency-gate.log, read-restore-instrument.log, plugin-tests.log}; git log/status.
>
> **Issues / caveats:** one stale-cwd git call recovered with an explicit workdir. Working tree had pre-existing uncommitted edits, so receipts.json digests were of a prior state (not reconciled by the probe). Discrepancy flagged: the repo frames the RFC comment as staged/unposted, while the external AGENTS.md context says an RFC reply (7441120986) was posted 2026-12-05. The probe reported the repo's internal framing and did not invent a link.

Probe verdict: **PASS** — a cold reader found the strategy, the stack, the real receipts, the boundary, and that the comment is downstream. The caveat is resolved in the repo: the 2026-12-05 assembled reply is a separate, already-posted artifact; the measured answer to the finale remains staged.
