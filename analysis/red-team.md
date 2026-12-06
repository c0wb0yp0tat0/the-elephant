[← map](../NAVIGATION.md) · [strategy](../STRATEGY.md) · [stack](../STACK.md) · [rig](../RIG.md) · [run record](../run-record.md) · [kernel](../kernel/)

# Red team + dissent — the strategy run

## 5. Red Team (disconfirming review before the word)

**Counter 1 — The core floor may never merge; the strategy depends on it.**
Response: it doesn't. The pilot path is a pinned local `git am` stack (floor + seam) with receipts; upstream merge is a courtesy queue. Residual risk: seam drift — pinned SHAs and CI against exact heads are the control.

**Counter 2 — The plugin route is just another fork of core logic.**
Response: `chain_core.py` is pure stdlib with an AST-enforced import test, and `hermes_adapter.py` has no private core imports; `hermes plugins validate` returns `ok: true`, `0 warnings`. The open row is the atomic-write callback, not the split.

**Counter 3 — A fresh repo is over-engineering; the doc chain is enough.**
Response: the flat substrate has no primary keys, no CAS, no indexed retrieval, no authority split, and no durable revocation. Failure-origin records need those properties; the thread's own evidence (#41963, `6.4%` lookup, `41.5%` move-on, `#116788`) says a note chain cannot enforce them.

**Counter 4 — The indexed-store choice is already decided.**
Response: it is not. `SQLite WAL + FTS5` is the leading candidate, not a commitment; the benchmark is an open row. The plan names the requirement (budgeted, keyed, revocable), not a foregone implementation.

**Counter 5 — The Windows gaps invalidate the portability claim.**
Response: they bound it. github-windows and WSL `wasirun-node` are named runtime-path gaps; avrea-windows is a provisioning failure. The claim is per-seat receipts with gaps named, never a pooled green.

**Counter 6 — The strategy is still a document, not work.**
Response: the verification pack is the answer — plugin 47/47, E8 0/8 + 82 tests, read-restore receipts, K-gate FAIL, WASI 7/7 under two runtimes, pin 34/34, kernel doctor. If the next probes (corpus, schema, bench) don't run, the strategy is not done.

**Counter 7 — The comment is being avoided.**
Response: the comment is downstream on purpose. It will be written from the receipts; writing it first is the failure mode that produced four rejected attempts.

**What would change the plan:** the pair's correction; a contradicting receipt; a cold reader failing to find the strategy; the `46`-session corpus proving unavailable; the indexed-store benchmark favoring another engine.

## 28. Team Mental Models

- Shared model: the room's answer is theirs; the roadmap is ours. Prediction: the pair will check real work and receipts, not prose. Evidence: every correction has been about flattening and missing the real rig — the model is holding.
- Reopen trigger: any correction that shows the shared model is wrong gets adopted without defense (see below).

## 37. Psychological Safety (dissent surfaced, not smoothed)

- "scope only the dang elephant" — adopted; the scope is the whole section 2.
- "that was not a proper 40/8" / "40 row list drift" — adopted; the method is executed, not tabulated as a substitute for work.
- "In this case there are no optional mechanisms" — adopted; all 40 fire, none marked absent or dormant.
- "the elephant is everything after this" — adopted; the full section is captured.
- "Only include what I asked you" — adopted; outside-section content is excluded.
- "Real strategy and a solid stack plan based on the real rig" — adopted; the strategy, stack, and verification pack now lead, and the comment is downstream.
- Each correction is recorded as evidence of where the prior model failed, not as an attack to be defended against.