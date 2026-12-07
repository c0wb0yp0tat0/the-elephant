# Track B fold — kvnloo/hermes-memory-chain `port/v0.1` (private, 2026-12-06)

**Decision:** fold `kvnloo/hermes-memory-chain@5422589029` (`port/v0.1`) into this strategy as the reference adapter and the DP1/DP3 seed. Do **not** build a parallel plugin and do **not** re-run the framework twice. Compare once, record the diff, and put the remaining work in the fresh repo.

**Why:** xngg1021's kudos (`7428983637`) is for this repo and this branch. It is real work: `chain_core.py` is pure stdlib, `hermes_adapter.py` is the thin host wrapper, the core-seam series is packaged, and the branch passes `47` tests with `hermes plugins validate` at `0 warnings` on this host (`verification/plugin-tests.log`, `verification/plugin-validate.json`).

## Mapping: my DP cut onto Kevin's actual files

| DP | In `port/v0.1` today | What the fresh repo adds |
|---|---|---|
| DP1 RootLock / storage | `chain_core.py`: `Host.lock`, `read_raw`, `anchor_path`, `doc_path`, `doc_stats`, `ENTRY_DELIMITER`; `hermes_adapter._held_view` holds the anchor lock across read + inventory; `_doc_view` runs doc writes through the host's atomic path | Generation CAS, append-only provenance journal, content-addressed entries, `SQLite WAL + FTS5` candidate, budgeted reads |
| DP2 Origin + Tombstone | `anchor_gate` refuses writes to unreferenced/orphaned docs (a proto-tombstone); `orphans()` lists them | Real tombstones, origin-authority planes, user-only invariant plane, revocation that survives summaries/background review |
| DP3 PureStub / retrieval | `read_doc`, `read_anchor`, `sanitize`, `transform_stub`, `chain_doc_names`, `orphans`; compaction stubs point back to the doc | Indexed search, failure-origin record schema, pagination/char budgets, content-hash drift detection |
| DP4 CompactionHook / pre-action guard | `transform_stub` + `on_compaction_stub`; `veto` + `on_pre_tool_call`; core-seam telemetry/host-service patches | Failure-time `pre_tool_call` lookup against the failure-origin ledger; closed telemetry denominator for plugin-handled reads |
| DP5 ThinGlue / adapters | `hermes_adapter.py`, `plugin.yaml`, `core-seam/against-main-plus-memv3-fix/` (hook bus, store veto, telemetry, host services) | CLI, MCP, CI, and WASI adapters; `deploy.sh`; seat receipts |

## What is different (and stays different)

- **Anchor model vs. keyed state.** The plugin chains `memories/docs/<name>.md` from `MEMORY.md` anchors and refuses unreferenced writes. The fresh repo is keyed state with generation CAS and an index; it is not anchor-budget-bound. Do not force the plugin to become the substrate.
- **Voluntary reads vs. enforced reads.** The plugin makes docs readable and teachable; it does not enforce failure-time lookup. The fresh repo's pre-action guard is the enforcement point.
- **Host engine dependency.** `hermes_adapter._write_doc` still routes doc writes through the host store engine via `services.memory_tool`; the atomic-write callback extraction is an open row, not a solved one.
- **No CLI/MCP/WASI adapters in the plugin.** `tests/direct_dispatch.py` is a test harness, not an adapter. Those are fresh-repo work.

## The fold, concretely

1. Track B pins `kvnloo/hermes-memory-chain@5422589029` (`port/v0.1`) and re-runs its 47 tests on every pin bump.
2. Track C reuses `chain_core.py` as the DP1/DP3 seed (MIT; xngg1021's thread input is public-domain) — either as a dependency or as a credited copy. **UNKNOWN until the first schema probe:** dependency vs. copy.
3. Fixes that belong to the plugin go to kvnloo's repo first; the fresh repo does not fork the adapter.
4. The fresh repo adds what the plugin deliberately does not have: indexed retrieval, failure-origin records, pre-action enforcement, origin authority, tombstones, and CLI/MCP/WASI adapters.
5. No second plugin run. The comparison is this file; the receipts are `verification/plugin-tests.log` and `verification/plugin-validate.json`.

## Verification on this host

- Base: `f7373501` + `core-seam/floor-141876/*.patch` + `core-seam/against-main-plus-memv3-fix/*.patch`.
- `pytest tests -q`: **47 passed** (`verification/plugin-tests.log`).
- `hermes plugins validate memory-chain --json`: `ok: true`, `warnings: []` (`verification/plugin-validate.json`).
- `test_core_is_harness_neutral.py` is part of the 47: core imports only stdlib; adapter has no private core imports; core works with plain files and no Hermes.
- `hermes plugins install kvnloo/hermes-memory-chain --ref 54225890294f35b7a5c9e13372a192929689a9de --yes-deps`: installs and enables by name (`verification/plugin-install.log`, `verification/plugin-install-enable.log`). Two packaging findings:
  - The installer warns that the repo root has no `plugin.yaml` (it lives in `memory-chain/`). The install still finds the manifest; catalog packaging should point at the plugin directory or add a root manifest.
  - `hermes plugins doctor memory-chain` misses the installed id, and `hermes plugins doctor <path>` fails on an unpatched core. With the seam on `PYTHONPATH`, doctor passes: `runtime discovery, manifest parsing, import, and registration passed`, 5 hooks (`verification/plugin-doctor-patched.log`).

## Open rows

- Dependency vs. credited copy for `chain_core.py` (decide at the schema probe).
- Atomic-write callback extraction so doc writes do not need the host store engine. Probe: `proto/fams/host.py` exercises a callback-only write path in the 18/18 suite; the adapter still uses the host engine today.
- CI activation and `hermes plugins install` path: install works; repo-root manifest warning and doctor id lookup are packaging rows for kvnloo's repo.
- Whether the fresh repo's index is `SQLite WAL + FTS5` (candidate, not decided).