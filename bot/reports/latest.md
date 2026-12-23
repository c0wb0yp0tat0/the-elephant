# Backlog watch — 2026-12-23T16:57:56Z

**8 change(s)** across 254 tracked items.

- [#175140](https://github.com/NousResearch/hermes-agent/issues/175140) new in scope: [Bug]: Unsloth Studio lazy-loaded models report native_context_length while unloaded and overflow recovery misses N-token context window
- [#175158](https://github.com/NousResearch/hermes-agent/issues/175158) new in scope: Memory provider silently loads as None when plugin path digest collides with a stale gateway-cached module
- [#175168](https://github.com/NousResearch/hermes-agent/issues/175168) new in scope: [Bug]: Desktop stays busy for 13–14 s after the final token in long chats with external memory (P1 requested)
- [#175224](https://github.com/NousResearch/hermes-agent/issues/175224) new in scope: [Bug]: Cold-cache pruning can invalidate replayed reasoning on Codex OAuth (prefix_mismatch)
- [#175282](https://github.com/NousResearch/hermes-agent/issues/175282) new in scope: memory tool crashes (AttributeError) on operations batch containing a bare string op
- [#168515](https://github.com/NousResearch/hermes-agent/issues/168515) comments 0→3 — **howardkent**: Quick note on #168554: its `_context_override_for_completed_route()` only handles an active `/model` session override. When no `/model` override is set (`override` is `None`), it returns `None` and still calls `_resolve_route_context(source
- [#168515](https://github.com/NousResearch/hermes-agent/issues/168515) comment created — **howardkent** Quick note on #168554: its `_context_override_for_completed_route()` only handles an active `/model` session override. When no `/model` override is set (`override` is `None`), it returns `None` and still calls `_resolve_route_context(source
- [#175282](https://github.com/NousResearch/hermes-agent/issues/175282) comment created — **whyyagswhy** Reproduced on `origin/main` `b27b2be52343b8b97be897f57f8a3a71e4fa4cc8` with an isolated `HERMES_HOME` and a seeded `MemoryStore`.

Minimal repro (unattended background-review origin):

```python
from tools.memory_tool import MemoryStore, me

## Rig receipts

- `proto` exit=0 — 33 passed in 0.10s
- `read-restore` exit=0 — RECEIPT_SHA256: 3ff6aee45b16d45b6d8db1084381c6447f549fd01ab72da11c4aedcb5071fba9
- `wasi-case-table` exit=0 — RESULT: CASE-TABLE-PASS

## Verification card

- 40/8 composition: **None/40 fired** (`None`)
- Kernel: CEG **valid**, decisions **valid** (1 decisions / 1 events)
- Digest sha256: `cbf9232ec132f8fb…`

*Read-only upstream. No comments, labels, closes, or assignments were written to NousResearch/hermes-agent. Human review required before any upstream action.*

@c0wb0yp0tat0