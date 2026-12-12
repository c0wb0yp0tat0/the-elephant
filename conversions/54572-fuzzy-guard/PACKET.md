# Conversion packet — #54572 → plugin land

**Issue:** [patch tool (replace mode) can edit the wrong region when old_string is not an exact match](https://github.com/NousResearch/hermes-agent/issues/54572)
**Author:** MaxFreedomPollard
**Fix source:** [PR #54575 — fix(patch): reject wrong-region matches in the fuzzy edit fallback](https://github.com/NousResearch/hermes-agent/pull/54575) — **closed, unmerged** (the upstream-churn case, exactly)
**Converted:** 2026-12-06

## Scope of this record

This packet records the 2026-12-06 conversion. Its six checks cover the original
snapshot. The 40/40 figure belongs to STRATEGY-STACK-20261206, not to a current
watch digest or a host-equivalence run. For a new release run both the core and
host tests in the engine at the proposed revision, with HERMES_AGENT_ROOT set.
Report missing measurements separately from a measured zero.

## What was done

The fix from PR #54575 was extracted into a **standalone pure-stdlib core** with a **thin adapter**, per the Q2 workflow (pin → git am → standalone repo → thin adapters → verify):

- `fuzzy_guard_core.py` — pure stdlib, zero host imports: the 0.90 content-similarity floor that rejects wrong-region fuzzy matches (unicode form + whitespace runs normalized away, so legitimate drift still passes)
- `hermes_adapter.py` — the only file that knows Hermes's patch internals; wires the core into the integration point from PR #54575
- `test_fuzzy_guard.py` — 6/6 cold tests, including the exact reproduction from the issue (the `audit_log` canary)

## Verification

- **Tests: 6 passed** (wrong-region rejected for both similarity strategies; legitimate whitespace/unicode drift still applies; non-similarity strategies untouched)
- **Kernel: CEG valid · decisions valid · PASS** (`kernel-run.sh`, `conversion-54572-ceg.json`, `conversion-54572-decisions.json`)
- **40/8 composition: 40/40 fired** (run-record STRATEGY-STACK-20261206)

## Credit

- Issue author: **MaxFreedomPollard** — the bug report
- Fix author: **PR #54575** — the fix itself
- This conversion: road-clearing only, no credit taken

## State

- [x] Packet prepared
- [x] Converted to standalone core + adapter
- [x] Tests pass (6/6)
- [x] Kernel-checked (CEG + decisions valid)
- [ ] Human approval (`/packet 54572 approve`)
- [ ] Author update on the GitHub side
