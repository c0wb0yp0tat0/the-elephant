[← map](../../NAVIGATION.md) · [strategy](../../STRATEGY.md) · [stack](../../STACK.md) · [rig](../../RIG.md) · [run record](../../run-record.md) · [kernel](../../kernel/)

[Executive Summary]
The strategy is dual-track plus a fresh repo: keep the core safety floor small (#141876 + #121 + the #118 seam), harden kvnloo's plugin route as the bridge, and build Failure-as-Memory + Governed State as a harness-neutral substrate with an indexed schema, failure-origin ledgers, origin-authority planes, enforced tombstones, and pre-action guards. The comment is downstream.

[Analysis Brief]
Problem domain: Complicated — the architecture is legible in the thread and the rig records, and the work is expert execution across code, storage, and transports. Evidence: xngg1021's 12-04 recommendation, 12-05 stack follow-up, and Axiomatic Design cut; section 2 of the finale; the fleet/lab/WASI records; and this host's verification pack (plugin 47/47, E8 0/8 + 82 tests, read-restore receipts, K-gate FAIL, WASI 7/7, pin 34/34, kernel doctor). Assumptions: xngg's upstream numbers are quoted, not re-derived. Uncertainty: the `46`-session corpus, the indexed-store choice, plugin install/CI, and the Windows WASI gaps are open rows. Alternatives deferred: comment-first drafting, core expansion, fixed-K recency, post-hoc-only reflection, waiting on upstream.

[Recommendation/Action Plan]
Execute Tracks A–D in order: freeze the core ask; harden the plugin route; stand up the DP1–DP3 fresh repo with cold + WASI identity; add failure-origin + pre-action enforcement; then run the contour, fleet, and replay. Reversibility: every track is additive or pinned, and the public answer stays staged. Success criterion: validator PASS, kernel CEG + decision ledger valid, renderer zero broken links, cold reader finds the strategy/stack/receipts, and the first probes execute.

[Next Steps/Exploration]
Stage the `46`-session replay corpus and pre-register the next-turn recovery metric; draft the DP1–DP3 schema + `Host` interface in a scratch branch; pre-register the fleet/WASI bench for the new core; then write the comment from the receipts. What would change the conclusion: the pair's correction, a contradicting receipt, the corpus proving unavailable, or the indexed-store benchmark favoring another engine.

[Artifact]
/root/workspace/repos/the-elephant/workers/worker-1/artifact.md