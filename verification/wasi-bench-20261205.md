# 8-seat WASI bench — seat-kit run 47522831924 (2026-12-05)

**Bench:** the kit's own 8-seat `seat-kit` workflow (`c0wb0yp0tat0/hermes-agent`, dispatch on main), not an improvised workflow. **Transport:** `kit/SEAT-KIT.sh --verify` on each seat, using the seat's already-kitted runtimes (no re-deploy). **Logical parts:** the WASI scorer (7-case decision table under a WASI runtime) plus the read-instrument/receipt check. **Run:** https://github.com/c0wb0yp0tat0/hermes-agent/actions/runs/47522831924 · head `f05a6d71c460d425e231062131400374b6353e73` · conclusion **failure** (avrea-windows pre-kit Python failure).

## The 8-seat result

| # | seat | runner | kit | WASI scorer | runtime | kit_sha256 | SEAT_RECEIPT |
|---|---|---|---|---|---|---|---|
| 1 | github-ubuntu | ubuntu-latest | KITTED | **CASE-TABLE-PASS** | wasm3-x86-64-v2 | `2fd6a9cd167cdab0b7abb2c757013f35f8db96854b072d04bc398e178b6d2fd2` | `7e44dd81d9d8a9de224131f33b59b4051ae55d4d2710891dfdb0fb00798d86d7` |
| 2 | seat-rig-rig | rig | KITTED | **CASE-TABLE-PASS** | wasmedge | `3b746c359e95380381360367b65c8cd6a8f6c56548734277093c37c66fbb4a91` | `5f95f495a43a76d80c7a8a312dc234d371cb14aeb13a45609bc232d7a754d9a8` |
| 3 | p0tat0-loom | loom | KITTED | **CASE-TABLE-PASS** | wasm3-x86-64-v2 | `3b746c359e95380381360367b65c8cd6a8f6c56548734277093c37c66fbb4a91` | `968cdc9f886d6fad0fe30468f5df3d662e8ee196fbad252b3ed5be0c73ed222d` |
| 4 | github-windows | windows-latest | KITTED | **no verdict — GAP** | wasmedge.exe / wasirun-node: no evidence | `b5c22b1d56ba2f2a44b68ec749bfc27f23723146eafc39672ad479adc8280ee0` | `abc7b7c6e146e9f3c4ca2fcd9fb1f3acaab757898382c5b25876319a65d1ca83` |
| 5 | avrea-linux-x64 | avrea-ubuntu-latest-2-vcpu | KITTED | **CASE-TABLE-PASS** | wasm3-x86-64-v2 | `2fd6a9cd167cdab0b7abb2c757013f35f8db96854b072d04bc398e178b6d2fd2` | `c15718d6e34e18ad9093f2961e2e0947466994c29abab7968c9a7fecd2b10171` |
| 6 | avrea-linux-arm64 | avrea-ubuntu-latest-arm-2-vcpu | KITTED | **CASE-TABLE-PASS** | wasm3-arm64 | `2fd6a9cd167cdab0b7abb2c757013f35f8db96854b072d04bc398e178b6d2fd2` | `794cef429c7f97992fef8e57f3b2c9ad91ad4de23bb812cd1594bcfbe13f5c87` |
| 7 | avrea-macos | avrea-macos-26-8-vcpu | KITTED | **CASE-TABLE-PASS** | wasm3 (built from source on the seat) | `c6d19dd30115b8c784f91099fc51fe892724f664a5f840741e316c66bcf2fa12` | `a31e1ce70e562234ed2f3a389f010bd32e3b5f550607dd51176b8a0f9d7061dc` |
| 8 | avrea-windows | avrea-windows-2025-2-vcpu | **NOT REACHED** — Python 3.15.2 provisioning failed (`uv: command not found` after install exit 1), 13s, no artifact | not run | — | — | — |

**Tally, 8 seats:** kit KITTED **7/8**; WASI scorer **PASS 6/8**, **no-verdict 1/8** (github-windows), **not run 1/8** (avrea-windows). The run is red because avrea-windows failed before the kit; that is the known Python 3.15.2 provisioning runner-state (the lesson: the revert to the exact green line confirms it is a runner-state finding, not a workflow issue), not a kit failure. github-windows is kitted and has a receipt, but the Windows WASI runtimes produce no verdict — that is a real Windows WASI runtime-path gap, not a kit red.

## The 9th seat (WSL2) — re-measured on the correct transport (run 47525137721)

The bench's own `seat-kit` WSL job (`145682746035`) misfired on transport — GitHub-hosted `windows-latest`, `wsl --install Ubuntu`, `--verify` on a fresh unkitted seat, hence `NOT KITTED`. That was a transport error, not a WSL finding. The seat was then re-measured the right way: the `seat-kit-wsl` workflow on `[self-hosted, windows]` (runner seat-win-wsl2 / seat-win-wsl2) against the **existing** `seat-win-wsl2` distro — no fresh OS install; the workflow aborts with `seat-win-wsl2_MISSING_DO_NOT_AUTO_IMPORT` if the distro is absent. Run **47525137721** (head after the seat-kit-wsl push on main), conclusion **success**, completed 2026-12-05T13:34:37Z.

Seat result (inside WSL2, Ubuntu/Python 3.10.12, x86_64, 6 core / 7554MB):

- SEAT-KIT: **KITTED** — all 400 manifest files present; read-restore instrument (60 cycles) **RESULT: ALL PASS** (RECEIPT_SHA256 `9ae32fde…a6307`); attack battery **ALL CASES CAUGHT**; escalation/enforcement probes match expected verdicts (ALL PASS · ALL PASS · FINDING); receipts match the 60-cycle pin.
- kit_sha256 `2fd6a9cd167cdab0b7abb2c757013f35f8db96854b072d04bc398e178b6d2fd2` (same kit line as github-ubuntu and the avrea-linux rows); SEAT_RECEIPT `093ec3e23ad13ede79343e7174bfdeb94add86d67600d2089d5a222ad9d7885c`; receipt written to `kit/receipts/seat-win-wsl2.json`.
- WASI scorer: **no verdict — GAP** (`runtime=wasirun-node CASE-TABLE-FAIL`: want=True got=None on 3 cases; no runtime on this seat reproduces the 7-case table) — the same Windows-stratum WASI runtime-path gap class as github-windows, not a kit red.

Consistency note (held, not resolved): the demonstration record (`DEMONSTRATION-RECORD-20261129.md`, 2026-11-29) shows `wsl | Ubuntu inside WSL2 | success | wasmedge`; this run's scorer found only `wasirun-node`, which failed the case table. The seat's runtime manifest (wasmedge present then, wasirun-node now) is the open question on that row — the kit + instrument state is green either way. Tracked alongside `WASMEDGE-WINDOWS-OBSERVATION-HELD.md`.

The 8-seat matrix is unaffected (WSL is the 9th row, not one of the 8).

## Receipts / artifacts

- `seat-kit-artifacts/seat-kit-<seat>.log` for the 7 kitted seats (the logs the workflow uploaded).
- `seat-kit-artifacts/WSL-job-145682746035.log`, `seat-kit-artifacts/avrea-windows-job-145682746244.log` (fetched from the run's job logs).
- WSL re-measure (correct transport): run page https://github.com/c0wb0yp0tat0/hermes-agent/actions/runs/47525137721 · artifact `seat-kit-wsl-log` (id 15934208676) · receipt `kit/receipts/seat-win-wsl2.json` (SEAT_RECEIPT `093ec3e2…7885c`).
- The run page: https://github.com/c0wb0yp0tat0/hermes-agent/actions/runs/47522831924
- Bench 40/8: `WASI-BENCH-40-8.md` (this run).
- Kernel: `runs/wasi-bench-20261205/run-ledger.db` + `ceg.json` / `decisions.json` and validations.
