# Running the full suite

Start in a clean checkout with Git 2.38+, Python 3.12 and Bash (Git Bash on Windows).
Use a fresh virtual environment. Setup requires network access.

```bash
DEPS=$(mktemp -d)
python -m pip install -r requirements.txt
python -m pip check
git clone https://github.com/NousResearch/hermes-agent.git "$DEPS/host"
git -C "$DEPS/host" checkout --detach a97930ecec60363a236a436391b7092df86aee40
git clone https://github.com/kvnloo/hermes-memory-chain.git "$DEPS/chain"
git -C "$DEPS/chain" checkout --detach 54225890294f35b7a5c9e13372a192929689a9de
export HERMES_AGENT_ROOT="$DEPS/host"
export KVNLOO_PLUGIN_CORE="$DEPS/chain/memory-chain"
python -I checks/pins.py
python -I checks/full_suite.py
```

Use `--out "$DEPS/results.xml"` for JUnit. Check `FULL_SUITE` for the tree and count.
In `checks/pins/base.sha256`, `# name` applies until `name.sha256` takes over.
Add `-  path` to the active sheet. Review `sh kernel/run.sh` changes and
`checks/expected.json` before committing. This never rebuilds historical data.

Integrate on the development branch, never on comparison refs. Start with
Foundation. ARK precedes Publish and Edition; publish the ledger checksum
before accepting Edition. Run Replay before Watch and Guard for receipts.
