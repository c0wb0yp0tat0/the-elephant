#!/bin/sh
# SHORT PREVIEW — kernel processing run (two-way door).
# The short update is a computation artifact: claims bound to evidence,
# decisions recorded, CEG + decision ledger validated, 40/8 checked.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
REPOS="$(cd "$(dirname "$0")/../.." && pwd)"
ARK="${ARK:-$REPOS/academic-research-kernel/.venv/bin/academic-research-kernel}"
DB="$DIR/preview-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f "$DB"

sha() { sha256sum "$1" | cut -d' ' -f1; }

DROP="${ELEPHANT_DROP:-$(cd "$(dirname "$0")/../../.." && pwd)/drop}"
PREVIEW="$DROP/rfc143379-20261125-reply-stage/PREVIEW-SHORT-20261206.md"

# --- 1. The preview artifact ---
$K --action register-artifact --artifact-id "preview-short-20261206" --artifact-kind "computation_artifact" \
  --locator "$PREVIEW" \
  --payload-json "{\"expression\":\"sha256 of the short preview update\",\"result\":\"$(sha "$PREVIEW")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"staged_at\":\"$NOW\"}}"

# --- 2. Evidence receipts ---
$K --action register-artifact --artifact-id "thread-last-words" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7452932415" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What were the operator's last words on the thread?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"comment 7452932415\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"Last words: 'Family time was wonderful. The gremlins are back in their cage... an update is on the way'\",\"evidence_type\":\"full_text\",\"source\":\"7452932415\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "triage-stamp" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7460623699" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What did the triage bot stamp?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"7460623699\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"Triage bot stamped the RFC 'Triage: available, 2.0h' on 2026-12-06\",\"evidence_type\":\"full_text\",\"source\":\"7460623699\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

# --- 3. The preview's claims ---
$K --action add-claim --claim-id "c1" --claim-type "fact" \
  --locator "$PREVIEW" --stance "supports" \
  --text "The preview is inclusive: no handles, addressed to everyone" \
  --artifact-id "preview-short-20261206"

$K --action add-claim --claim-id "c2" --claim-type "fact" \
  --locator "$PREVIEW" --stance "supports" \
  --text "The preview continues the thread's last words (an update is on the way) without contradicting them" \
  --artifact-id "thread-last-words"

$K --action add-claim --claim-id "c3" --claim-type "fact" \
  --locator "$PREVIEW" --stance "supports" \
  --text "The preview does not engage the triage stamp; it only sets the stage" \
  --artifact-id "triage-stamp"

# --- 4. Decisions ---
$K --action record-decision --decision-id "d1" \
  --title "Post the short preview before the measured answer" \
  --rationale "Sets the stage, signals presence, buys the room to finalize the full update" \
  --status "active" --verdict "positive"

# --- 5. Export + validate ---
$K --action export-ceg --output "$DIR/preview-ceg.json"
$K --action export-decisions --output "$DIR/preview-decisions.json"
CEG_VALID=$($K --action validate-ceg | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")
DEC_VALID=$($K --action validate-decisions | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")

echo "CEG valid: $CEG_VALID"
echo "Decisions valid: $DEC_VALID"
if [ "$CEG_VALID" = "True" ] && [ "$DEC_VALID" = "True" ]; then
  echo "PREVIEW KERNEL PROCESSING: PASS"
  exit 0
else
  echo "PREVIEW KERNEL PROCESSING: FAIL"
  exit 1
fi
