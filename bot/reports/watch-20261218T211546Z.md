# Backlog watch — 2026-12-18T21:15:46Z

**5 change(s)** across 200 tracked items.

- [#172717](https://github.com/NousResearch/hermes-agent/issues/172717) new in scope: Compression exhaustion hides the original project chat in Desktop and Conduit
- [#172750](https://github.com/NousResearch/hermes-agent/issues/172750) new in scope: [Bug]: v1.0.7 Docker image records the py&lt;3.14-gated neutts extra, so stage2's dependency refresh fails and plugin deps (honcho-ai) vanish
- [#172751](https://github.com/NousResearch/hermes-agent/issues/172751) new in scope: [Bug]: /compact can never succeed in a Bot Chat — split needs an admission, but the command's own turn holds the conversation-root lease (session_split_failed: admission_conflict)
- [#172790](https://github.com/NousResearch/hermes-agent/issues/172790) new in scope: [Bug]: dashboard memory provider setup runs install commands of a provider in plugins.disabled
- [#172790](https://github.com/NousResearch/hermes-agent/issues/172790) comment created — **argus-nous[bot]** #172789 aims to fix this: the dashboard memory provider setup endpoint rejects providers listed in `plugins.disabled` with HTTP 409 before saving values or running install steps.

&lt;!-- argus:v1 item=172790 --&gt;

## Rig receipts

- `proto` exit=0 — 33 passed in 0.07s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `32112a327d63c779…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0