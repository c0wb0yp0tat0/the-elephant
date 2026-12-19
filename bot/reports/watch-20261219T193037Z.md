# Backlog watch — 2026-12-19T19:30:37Z

**4 change(s)** across 211 tracked items.

- [#173233](https://github.com/NousResearch/hermes-agent/issues/173233) new in scope: [Bug]: Background review and curator degrade memory and skills over time; the only way to stop it is to disable learning entirely
- [#173254](https://github.com/NousResearch/hermes-agent/issues/173254) new in scope: Auto-recall re-injects memories extracted from the current session (no way to exclude them)
- [#172750](https://github.com/NousResearch/hermes-agent/issues/172750) comments 0→3 — **teknium1**: Thanks @itnkr and @Isto1966. I reproduced the Python 3.14 rejection in Docker. #173286 (785bd5ea63c91) carries @xytxg’s build fix plus recovery for stale volumes. The original 55-extra fallback record now selects the image offline when no a
- [#172750](https://github.com/NousResearch/hermes-agent/issues/172750) comment created — **teknium1** Thanks @itnkr and @Isto1966. I reproduced the Python 3.14 rejection in Docker. #173286 (785bd5ea63c91) carries @xytxg’s build fix plus recovery for stale volumes. The original 55-extra fallback record now selects the image offline when no a

## Rig receipts

- `proto` exit=0 — 33 passed in 0.07s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `cf57f33209613170…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0