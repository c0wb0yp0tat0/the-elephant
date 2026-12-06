#!/bin/sh
# THE ELEPHANT — academic-research-kernel run from xngg1021's current source (3.1.0).
# Claim–evidence graph + pre-registered decision ledger + SHA-bound receipts.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$DIR")"
ARK="/root/workspace/repos/academic-research-kernel/.venv/bin/academic-research-kernel"
DB="$DIR/elephant-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f "$DB"

sha() { sha256sum "$1" | cut -d' ' -f1; }

# --- evidence receipts (full fidelity source capture) ---
$K --action register-artifact --artifact-id "xngg-finale-7442867660" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7442867660" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What does the elephant answer to the three backlog questions?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"xngg1021 finale comment 7442867660 section 2\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"Q1/Q2/Q3 verbatim\"}],\"claims\":[{\"claim\":\"Q1: no more cherry-pick offers; the numbers are the answer\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q1\",\"support_status\":\"supported\"},{\"claim\":\"Q2: plugin-first, own the roadmap; pure-stdlib standalone repos with thin adapters\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q2\",\"support_status\":\"supported\"},{\"claim\":\"Q3: stop hunting triage-mislabel root causes; absentee governance\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q3\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "ack-7443644943" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7443644943" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What did we promise in reply?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"our acknowledgment comment 7443644943\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"the measured answer comes back after family time\",\"evidence_type\":\"full_text\",\"source\":\"7443644943\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "read-kit-receipt" --artifact-kind "computation_artifact" \
  --locator "$DIR/read-kit-receipt.json" \
  --payload-json "{\"expression\":\"sha256 of the read kit's four-variant envelope receipt\",\"result\":\"$(sha "$DIR/read-kit-receipt.json")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"envelope\":\"GREEN-GREEN-GREEN-RED CONFIRMED\"}}"

# --- byte-pinned artifacts ---
for spec in "plan-md:PLAN.md" "answer-md:ANSWER.md" "run-record-md:run-record.md" "worker-artifact:workers/worker-1/artifact.md" "worker-summary:workers/worker-1/summary.md" "capture-md:capture.md" "analysis-spine:analysis/spine-and-governance.md" "analysis-red-team:analysis/red-team.md" "analysis-instruments:analysis/instruments-and-generation.md" "analysis-holds:analysis/holds.md" "validation-txt:validation.txt"; do
  aid="${spec%%:*}"; file="${spec#*:}"
  $K --action register-artifact --artifact-id "$aid" --artifact-kind "computation_artifact" \
    --locator "$ROOT/$file" \
    --payload-json "{\"expression\":\"sha256 of $file\",\"result\":\"$(sha "$ROOT/$file")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{}}"
done

# --- claims ---
$K --action add-claim --claim-id "C1" --claim-type "empirical" --locator "section 2, Q1" --stance supports \
  --text "Q1: no new cherry-pick offers; the existing #54572 offer stands as-is; the numbers are the answer." \
  --artifact-id "xngg-finale-7442867660"
$K --action add-claim --claim-id "C2" --claim-type "empirical" --locator "section 2, Q2" --stance supports \
  --text "Q2: plugin-first fully; git am patch stack at a pin; pure-stdlib standalone repos with thin adapters; the can't-do list as boundary." \
  --artifact-id "xngg-finale-7442867660"
$K --action add-claim --claim-id "C3" --claim-type "empirical" --locator "section 2, Q3" --stance supports \
  --text "Q3: no more energy on triage mislabels; absentee governance is not fixable from outside; verification comments stand as receipts." \
  --artifact-id "xngg-finale-7442867660"
$K --action add-claim --claim-id "C4" --claim-type "decision" --locator "PLAN.md" --stance supports \
  --text "Adopt the elephant, all three, as the measured plan; the §1 loose ends are Q2 stack inputs, not scope." \
  --artifact-id "plan-md"
$K --action add-claim --claim-id "C5" --claim-type "identity" --locator "kernel/receipts.json" --stance supports \
  --text "PLAN.md, ANSWER.md, run-record.md, the worker artifact/summary, the analysis files, capture.md and validation.txt are byte-identified by the sha256 values registered in this ledger." \
  --artifact-id "run-record-md"
$K --action add-claim --claim-id "C6" --claim-type "question" --locator "ANSWER.md" --stance supports \
  --text "The measured answer is staged and word-gated; it posts only on the pair's word, with receipts attached." \
  --artifact-id "answer-md"
$K --action add-claim --claim-id "C7" --claim-type "empirical" --locator "kernel/read-kit-receipt.json" --stance supports \
  --text "The read kit's four-variant envelope ran on this host: GREEN-GREEN-GREEN-RED CONFIRMED, receipt 3ff6aee4…." \
  --artifact-id "read-kit-receipt"
$K --action add-claim --claim-id "C8" --claim-type "decision" --locator "run-record.md" --stance supports \
  --text "All 40 mechanisms fired with observable evidence; none optional, none absent." \
  --artifact-id "run-record-md"

# --- links (acyclic) ---
$K --action link-claims --claim-id "C4" --target-claim-id "C1" --relation "depends_on"
$K --action link-claims --claim-id "C4" --target-claim-id "C2" --relation "depends_on"
$K --action link-claims --claim-id "C4" --target-claim-id "C3" --relation "depends_on"
$K --action link-claims --claim-id "C5" --target-claim-id "C4" --relation "depends_on"
$K --action link-claims --claim-id "C6" --target-claim-id "C5" --relation "depends_on"
$K --action link-claims --claim-id "C8" --target-claim-id "C5" --relation "depends_on"
$K --action link-claims --claim-id "C8" --target-claim-id "C7" --relation "depends_on"

# --- decision ledger (pre-registered) ---
$K --action record-decision --decision-id "d0" --title "Explore the elephant scope" \
  --rationale "The finale's §2 is the acknowledged obligation; §1 is stack input only." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d1" --basis-decision-id "d0" \
  --title "Q1: no new cherry-pick offers; #54572 stands as-is" \
  --rationale "Unreviewed self-merges drive chain-reaction regressions faster than external cherry-picks are read." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d2" --basis-decision-id "d0" \
  --title "Q2: plugin-first; git am at a pin; pure-stdlib repos with thin adapters" \
  --rationale "Decouple the schedule from upstream; the can't-do list is the boundary." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d3" --basis-decision-id "d0" \
  --title "Q3: stop hunting triage-mislabel root causes" \
  --rationale "Absentee governance is not a bug fixable from outside; receipts stand." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d4" --basis-decision-id "d0" \
  --title "A 40-row status list as the deliverable" \
  --rationale "Two attempts produced status tables instead of an executed method; the operator rejected both." \
  --is-negative-result --artifact-id "run-record-md" --status "active" --verdict "negative"
$K --action record-decision --decision-id "d5" --basis-decision-id "d0" \
  --title "Canonical-source-first full 40/8 + real kernel run" \
  --rationale "Load the owning catalog/skill/contract first; every mechanism fires with observable evidence; gates are executable." \
  --status "active" --verdict "positive"
$K --action transition-decision --decision-id "d4" --status "pruned" --reason "superseded" --superseded-by "d5"
$K --action record-decision --decision-id "d6" --basis-decision-id "d5" \
  --title "Post the measured answer only on the pair's word" \
  --rationale "The answer is staged; receipts attach before any public move." \
  --status "active" --verdict "positive"

# --- export + validate ---
$K --action export-ceg --output "$DIR/elephant-ceg.json"
$K --action validate-ceg > "$DIR/elephant-ceg-validation.json"
$K --action export-decisions --output "$DIR/elephant-decisions.json"
$K --action validate-decisions > "$DIR/elephant-decisions-validation.json"

# --- SHA-bound receipts for every load-bearing file ---
python3 - "$ROOT" "$DIR" <<'PY'
import hashlib, json, pathlib, sys
root, kdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
files = ["PLAN.md","ANSWER.md","README.md","run-record.md","capture.md","validation.txt",
         "workers/worker-1/artifact.md","workers/worker-1/summary.md",
         "analysis/spine-and-governance.md","analysis/red-team.md",
         "analysis/instruments-and-generation.md","analysis/holds.md",
         "kernel/read-kit-receipt.json","kernel/elephant-ceg.json",
         "kernel/elephant-ceg-validation.json","kernel/elephant-decisions.json",
         "kernel/elephant-decisions-validation.json"]
out = {"algorithm":"sha256","generated_at":__import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"files":{}}
for rel in files:
    p = root/rel
    out["files"][rel] = hashlib.sha256(p.read_bytes()).hexdigest()
(kdir/"receipts.json").write_text(json.dumps(out, indent=2) + "\n")
print("RECEIPTS WRITTEN", len(out["files"]))
PY
echo "ELEPHANT KERNEL DONE"