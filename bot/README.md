# Backlog watch — the human-gated bot (private)

**Purpose:** watch `NousResearch/hermes-agent`'s backlog, run the rig's checks on what changed, and put a receipt-backed digest in front of the human gate. It never writes upstream.

## Shape

- **Event/schedule:** GitHub Actions cron (`.github/workflows/backlog-watch.yml`) or a local `no_agent` cron. The watchdog is silent when idle.
- **Read:** authenticated `gh api` against the upstream repo — tracked issues/PRs plus `tool/memory` and `area/compression` searches.
- **Diff:** state-file snapshot; only changes print. First run baselines and announces.
- **Verify:** the rig's instruments run on change — read-restore envelope, WASI case table, DP1–DP3 probe. Logs land in `bot/receipts/`.
- **Kernel:** `record_digest.py` registers the digest as a computation artifact, adds a decision claim, and exports CEG + decision-ledger receipts to `bot/receipts/`.
- **Human gate:** a private GitHub issue in this repo, assigned to `@c0wb0yp0tat0`, updated only on changes. No Telegram, no extra dashboard.
- **Upstream:** read-only. No comments, labels, closes, assignments, or PRs on `NousResearch/hermes-agent`.

## Usage

```bash
# baseline (first run), local state, no issue writes
python3 bot/backlog_watch.py --baseline --no-issue --state /tmp/backlog-state.json

# normal local run with rig verification + kernel receipts
python3 bot/backlog_watch.py --verify --record

# dispatch the full seat battery (human-approved only)
python3 bot/backlog_watch.py --dispatch-bench
```

## State and outputs

- State: `~/.hermes/state/backlog-watch.json` locally; in CI, `bot/state.json` is restored/saved with `actions/cache` (unique key per run, prefix restore) so tick-by-tick etag/seen-event updates never hit git. The committed `bot/state.json` is the seed; digests and receipts commit only on change.
- Digest: `bot/outbox/latest.json` + `latest.md`.
- Receipts: `bot/receipts/` (instrument logs, kernel CEG/decision exports, and the verification card — 40/8 composition + kernel verdicts + instrument signals).
- Ledger: `bot/ledger.db` (gitignored; exports are the durable record).

## Verification contract

- First run prints the baseline and creates the private issue.
- Second run is silent.
- A forced state change produces exactly one change report; `--replay-events FILE` replays a saved event list through the same path for deterministic tests.
- Upstream is never written.