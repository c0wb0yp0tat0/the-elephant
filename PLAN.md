[← map](NAVIGATION.md) · [answer](ANSWER.md) · [run record](run-record.md) · [kernel](kernel/)

# THE ELEPHANT — what it takes (measured plan, 2026-12-06)

**What the elephant is:** the whole of section 2 — an ecosystem whose contribution queue outruns its governance, and the answer already in the comment: own your stack, stop feeding the queue, ship for real people. It is not a Q&A digest, and there is no separate bigger elephant.

**Scope:** everything from "### 2. Naming the elephant in the room — a candid personal answer to your three backlog questions" through the end of xngg1021's comment 7442867660. Section 1 and the preamble are out of scope. The source is captured at `kernel/evidence/section-2.md`; the chart at `kernel/evidence/hermes_upstream_entropy_and_backlog_20261205.png`.

## The stance — ownership

- Drop any illusion of relying on upstream maintainers; take full ownership of our own stack. Accepted as the frame for everything below, not as a footnote.
- The measure is relief in production for real people, not movement in a 54,000-item backlog.

## Q3 — Triage mislabels: don't waste energy (absentee governance)

- Not a labeling-script bug. #54572 and four-month-merged #72269 (`Triage: available`) are routine. The record: #164199 (55-day default logging, credential-error strings in `auth.json`) tagged `type/security` + `area/auth` and simultaneously `P3` + unrelated `area/compression`; #161554 (cross-provider credential reads) at zero maintainer replies; #112628 (silent Windows gateway deaths) relabeled `type/feature` + `P3` for two months, with the `argus:v1` bot still promoting #112638 seventeen days after a four-bug review landed on it; #106742 (`+184,316 / -48,158`, self-merged with zero human approvals) broke session authority and routed **172** post-merge reports to already-closed #134889; the only comprehensive tracker for **227** open post-#106742 regressions (#143547) is maintained voluntarily by `dokterdok`, not Nous staff.
- Action: no more root-cause hunts on labels. Our verification comments on #54572 and #72269 stand as the receipts. #143547 is community-maintained, not ours.
- Receipt: the answer states stop; no new triage-label work opened.

## Q1 — Cherry-picks: NO

- Unreviewed self-merges drive chain-reaction regressions faster than external cherry-picks will ever be read.
- Snapshot (quoted, `main` at `b49e4ff02d`, 2026-12-05 UTC): **82,623 commits** (`+2,601` in four days), **29,592 files**, **34,273 open PRs**, **20,081 open issues** (**54,354 open items**), **60,600 closed-unmerged PRs**; in the latest 10 merges, **9/9** non-catalog code PRs were self-merged with zero human approvals.
- Cascades accepted as evidence:
  1. This thread: `56ee8a5cc6` deleted `memory(action="read")` → blind overwrites + `6/8` echo leaks → #141876 still queued six weeks later.
  2. #115986's global 256K cap self-merged 59 minutes after opening with 0 reviews → #125235 cache economics across 26 vendors + #117915 ratio overrides → reverted nine days later (#126064) → #144177/#144216 fallout.
  3. #81606 stream-hook fix → #102203 double print → five broken drive-by PRs → #144219 fixed TUI/Desktop 52 days later, classic CLI still broken.
  4. #106742 (`+184K` self-merge) + version rollback → #138912/#140060 → #140234 (`+1,186`, bot-only comments) → #144145 `storage_unavailable` lockouts; `gateway/session_local_migration.py` took **29** trunk commits (**25** reactive fixes) in 52 days.
  - External PRs fare no better: #119112 (fixing #110126 with tests) sat at zero reviews while a maintainer self-merged parallel rewrite #121543 two days later without referencing it, leaving #110126 open months later.
- Action: no new cherry-pick offers. The one public offer on #54572 stands as-is; nothing new is offered.
- Receipt: the answer states no; #54572 verified untouched; no new offer posted.

## Q2 — Plugin-first: YES, 100%

- Stop waiting for permission and command our own roadmap.
- **Courtesy queue:** #141876 and the tiny hook seam stay queued upstream as a good-faith courtesy; our schedule decouples from upstream completely.
- **Host-level fixes (#54572, #141876, the seam):** pin a verified commit and apply our own `git am` patch stack locally so our users get immediate relief.
- **Durable ideas:** zero-host-import, pure-stdlib standalone repositories (the shape of kvnloo's `chain_core.py`) with thin adapters for Hermes, MCP, or plain CLI — so upstream churn can never hold the work hostage again.
- **Can't-do list first:** no memory-store replacement, no cross-profile writes, no auto-merge into the host.
- Receipts: stack applied at the pin; plugin repo scaffolded private; can't-do list committed; adapter imports nothing from the host.

## The closing wish — the success criterion

- Take the work out of the issue queue and into the real world; land cleanly in production; serve the offline community and practitioners. Shipping dependable tools that actually serve real people matters infinitely more than waiting on a merge button in a `54,000`-item backlog.
- Our measure: user relief and production landing, not upstream merge state.

## The measured answer (thread comment)

Staged, word-gated: accepts the candid answer in full — the ownership stance, Q1 no, Q2 yes, Q3 stop, and the closing wish — and promises the receipts. Posts only on the pair's word.

## Order of operations

1. Ownership stance + Q2: pin, patch stack, standalone repo, can't-do list.
2. Q1/Q3: answer staged with the full evidence.
3. Kernel receipts attached → the pair's word → the answer posts.

## Honest limits

- All upstream numbers and cascade details are quoted from xngg1021's 2026-12-05 snapshot, not re-derived; the chart is captured at `kernel/evidence/`.
- External dependencies (kvnloo's pushes) are named; the plugin timeline is not promised.
- The #54572 offer is left as-is; not withdrawn.
- Everything outside the named section is excluded from this scope.