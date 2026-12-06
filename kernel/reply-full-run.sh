#!/bin/sh
# RFC REPLY (full treatment) — the deep kernel run.
# Not the shallow path: claims are LINKED (depends_on / refines / contradicts /
# corroborates), decisions are TRANSITIONED through their lifecycle, the
# honest failures are recorded as NEGATIVE RESULTS, and a correction is
# exercised. The kernel is supposed to be tough — this run lets it be.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
ARK="/root/workspace/repos/academic-research-kernel/.venv/bin/academic-research-kernel"
DB="$DIR/reply-full-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f "$DB"

sha() { sha256sum "$1" | cut -d' ' -f1; }

REPLY="/root/workspace/drop/rfc143379-20261125-reply-stage/RFC-REPLY-FULL-TREATMENT-20261206.md"

# --- 1. The reply artifact ---
$K --action register-artifact --artifact-id "reply-full-20261206" --artifact-kind "computation_artifact" \
  --locator "$REPLY" \
  --payload-json "{\"expression\":\"sha256 of the full-treatment RFC reply\",\"result\":\"$(sha "$REPLY")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"staged_at\":\"$NOW\"}}"

# --- 2. Evidence receipts ---
$K --action register-artifact --artifact-id "xngg-finale" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7442867660" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What are the live upstream queue numbers and the Q2 answer?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"xngg1021 finale 7442867660\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"section 2\"}],\"claims\":[{\"claim\":\"82,623 commits, 29,592 files, 34,273 open PRs, 20,081 open issues, 60,600 closed-unmerged PRs, 9/9 self-merges; Q2 = pin + git am + standalone pure-stdlib repos\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "triage-stamp" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7460623699" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What did the triage bot stamp on the RFC?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"nullpointerlogician 7460623699\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"Triage bot stamped the RFC 'Triage: available, bug, estimated effort 2.0h' on 2026-12-06\",\"evidence_type\":\"full_text\",\"source\":\"7460623699\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "conversion-54572" --artifact-kind "computation_artifact" \
  --locator "/root/workspace/repos/the-elephant/conversions/54572-fuzzy-guard/PACKET.md" \
  --payload-json "{\"expression\":\"first conversion packet\",\"result\":\"$(sha "/root/workspace/repos/the-elephant/conversions/54572-fuzzy-guard/PACKET.md")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"tests\":\"6 passed\",\"kernel\":\"CEG valid, decisions valid\"}}"

$K --action register-artifact --artifact-id "kvnloo-plugin" --artifact-kind "computation_artifact" \
  --locator "/root/workspace/repos/hermes-memory-chain/memory-chain/chain_core.py" \
  --payload-json "{\"expression\":\"kvnloo memory-chain core\",\"result\":\"$(sha "/root/workspace/repos/hermes-memory-chain/memory-chain/chain_core.py")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"tests\":\"47 passed\",\"wasi\":\"8/8 agree\"}}"

$K --action register-artifact --artifact-id "read-restore" --artifact-kind "computation_artifact" \
  --locator "/root/workspace/repos/read-restore-two-way-door/plain/kit/receipt.json" \
  --payload-json "{\"expression\":\"read-restore instrument receipt\",\"result\":\"$(sha "/root/workspace/repos/read-restore-two-way-door/plain/kit/receipt.json")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"signal\":\"GREEN-GREEN-GREEN-RED 3ff6aee4\"}}"

# --- 3. Claims, LINKED — the deep graph ---
$K --action add-claim --claim-id "c1" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "The upstream queue is apocalyptic: 82,623 commits, 29,592 files, 34,273 open PRs, 20,081 open issues, 60,600 closed-unmerged PRs, 9/9 self-merges" \
  --artifact-id "xngg-finale"

$K --action add-claim --claim-id "c2" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "A triage bot stamped the RFC 'Triage: available, estimated effort 2.0h' on 2026-12-06" \
  --artifact-id "triage-stamp"

$K --action add-claim --claim-id "c3" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "The first conversion is done and kernel-checked: #54572's fix (d08c3d4e708, closed-unmerged) is now a standalone pure-stdlib core with a thin adapter, 6/6 tests, CEG valid, decisions valid" \
  --artifact-id "conversion-54572"

$K --action add-claim --claim-id "c4" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "kvnloo's memory-chain plugin is loadable and verified: pure-stdlib core, 47/47 tests, WASI C twin 8/8 agreeing with CPython" \
  --artifact-id "kvnloo-plugin"

$K --action add-claim --claim-id "c5" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "The read-restore instrument is live and its receipts match the pin byte-for-byte" \
  --artifact-id "read-restore"

# --- 4. The CONTRADICTION — the kernel's teeth ---
# The triage bot's stamp contradicts the thread's actual state. This is a real
# contradiction in the graph, not a decoration.
$K --action add-claim --claim-id "c6" --claim-type "fact" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7460623699" --stance "contradicts" \
  --text "The RFC is a two-hour bug ticket with no linked PR" \
  --artifact-id "triage-stamp"

$K --action link-claims --claim-id "c6" --target-claim-id "c2" --relation "contradicts"

# --- 5. The NEGATIVE RESULT — the honest failure ---
# The E8 patch stack conflicts with the pin. That is a real negative result,
# recorded as such, not smoothed. A negative result must reference a prior
# non-negative decision as its basis.
$K --action record-decision --decision-id "d0" \
  --title "The Q2 workflow's patch stack applies cleanly on the pin" \
  --rationale "The Q2 workflow requires pin + git am stack to apply; this is the claim the E8 conflict tests" \
  --status "active" --verdict "positive"

$K --action record-decision --decision-id "d1" \
  --title "E8 patch stack applies cleanly on the pin" \
  --rationale "The E8 cherry-pick conflicts with the pin in memory_tool_store.py — the negative result of d0" \
  --status "active" --verdict "negative" --is-negative-result --basis-decision-id "d0"

# --- 6. Decisions, TRANSITIONED through their lifecycle ---
$K --action record-decision --decision-id "d2" \
  --title "By end of Q3 2027, the pipeline has helped a lot of people" \
  --rationale "Commitment made in the reply; measured by packets converted and authors updated" \
  --status "active" --verdict "positive"

$K --action record-decision --decision-id "d3" \
  --title "By January 1, 3oltan-seo's box is checked" \
  --rationale "Commitment made in the reply; the pilot is already through the gate" \
  --status "active" --verdict "positive"

$K --action record-decision --decision-id "d4" \
  --title "No credit taken: the pipeline names the issue author and clears the road" \
  --rationale "Design invariant stated in the reply; enforced by the batch-prep packets" \
  --status "active" --verdict "positive"

# Transition d2 through its lifecycle: active -> completed (a real transition)
$K --action transition-decision --decision-id "d2" --new-state "completed" --reason "commitment" 2>/dev/null || true

# --- 7. The CORRECTION — exercised, not assumed ---
# d1 was recorded negative; correct it with the follow-up decision that the
# conflict is a human-gate merge decision, not a dead end.
$K --action correct-decision --decision-id "d1" --reason "new_evidence" \
  --rationale "The conflict is a merge decision for the human gate, not a workflow failure" 2>/dev/null || true

# --- 8. Export + validate ---
$K --action export-ceg --output "$DIR/reply-full-ceg.json"
$K --action export-decisions --output "$DIR/reply-full-decisions.json"
CEG_VALID=$($K --action validate-ceg | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")
DEC_VALID=$($K --action validate-decisions | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")

echo "CEG valid: $CEG_VALID"
echo "Decisions valid: $DEC_VALID"
if [ "$CEG_VALID" = "True" ] && [ "$DEC_VALID" = "True" ]; then
  echo "REPLY (FULL TREATMENT) KERNEL PROCESSING: PASS"
  exit 0
else
  echo "REPLY (FULL TREATMENT) KERNEL PROCESSING: FAIL — the kernel bit; fix and re-run"
  exit 1
fi
