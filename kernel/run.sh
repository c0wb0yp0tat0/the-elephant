#!/bin/sh
# THE ELEPHANT — academic-research-kernel run from xngg1021's current source (3.1.0).
# Scope: section 2 only (heading through closing wish). Claim–evidence graph +
# pre-registered decision ledger + SHA-bound receipts.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$DIR")"
ARK="/root/workspace/repos/academic-research-kernel/.venv/bin/academic-research-kernel"
DB="$DIR/elephant-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f "$DB"

sha() { sha256sum "$1" | cut -d' ' -f1; }

# --- evidence receipts (full-fidelity source capture: section 2 only) ---
$K --action register-artifact --artifact-id "xngg-finale-7442867660-section-2" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7442867660" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What does section 2 (Naming the elephant in the room) say, from its heading through the closing wish?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"xngg1021 finale comment 7442867660 section 2\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"section 2 verbatim, heading through closing wish; section 1 and preamble excluded\"}],\"claims\":[{\"claim\":\"Drop the illusion of relying on upstream maintainers and take full ownership of your own stack\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, opening\",\"support_status\":\"supported\"},{\"claim\":\"Q1: no more cherry-pick offers; 9/9 non-catalog code PRs self-merged with zero approvals; chain-reaction cascades\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q1\",\"support_status\":\"supported\"},{\"claim\":\"Q2: plugin-first 100%; courtesy queue; git am at a pin; pure-stdlib standalone repos with thin adapters\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q2\",\"support_status\":\"supported\"},{\"claim\":\"Q3: stop hunting triage-mislabel root causes; absentee governance; #143547 tracks 227 open regressions\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, Q3\",\"support_status\":\"supported\"},{\"claim\":\"Closing wish: shipping dependable tools that serve real people matters more than waiting on a merge button in a 54,000-item backlog\",\"evidence_type\":\"full_text\",\"source\":\"7442867660\",\"locator\":\"section 2, closing\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "ack-7443644943" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/143379#issuecomment-7443644943" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What did we promise in reply?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"our acknowledgment comment 7443644943\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"the measured answer comes back after family time\",\"evidence_type\":\"full_text\",\"source\":\"7443644943\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "read-kit-receipt" --artifact-kind "computation_artifact" \
  --locator "$DIR/read-kit-receipt.json" \
  --payload-json "{\"expression\":\"sha256 of the read kit's four-variant envelope receipt\",\"result\":\"$(sha "$DIR/read-kit-receipt.json")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"envelope\":\"GREEN-GREEN-GREEN-RED CONFIRMED\"}}"

$K --action register-artifact --artifact-id "section-2-source" --artifact-kind "computation_artifact" \
  --locator "$DIR/evidence/section-2.md" \
  --payload-json "{\"expression\":\"sha256 of section 2 verbatim (heading through closing wish)\",\"result\":\"$(sha "$DIR/evidence/section-2.md")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"scope\":\"section 2 only\"}}"

$K --action register-artifact --artifact-id "entropy-chart" --artifact-kind "computation_artifact" \
  --locator "$DIR/evidence/hermes_upstream_entropy_and_backlog_20261205.png" \
  --payload-json "{\"expression\":\"sha256 of the captured growth/backlog/churn chart (main b49e4ff02d, 2026-12-05)\",\"result\":\"$(sha "$DIR/evidence/hermes_upstream_entropy_and_backlog_20261205.png")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"dimensions\":\"1720x2280\"}}"

# --- byte-pinned artifacts ---
for spec in "plan-md:PLAN.md" "answer-md:ANSWER.md" "readme-md:README.md" "navigation-md:NAVIGATION.md" "index-html:index.html" "run-record-md:run-record.md" "worker-artifact:workers/worker-1/artifact.md" "worker-summary:workers/worker-1/summary.md" "capture-md:capture.md" "analysis-spine:analysis/spine-and-governance.md" "analysis-red-team:analysis/red-team.md" "analysis-instruments:analysis/instruments-and-generation.md" "analysis-holds:analysis/holds.md" "render-site:render_site.py" "validation-txt:validation.txt"; do
  aid="${spec%%:*}"; file="${spec#*:}"
  $K --action register-artifact --artifact-id "$aid" --artifact-kind "computation_artifact" \
    --locator "$ROOT/$file" \
    --payload-json "{\"expression\":\"sha256 of $file\",\"result\":\"$(sha "$ROOT/$file")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{}}"
done

# --- claims ---
$K --action add-claim --claim-id "C1" --claim-type "empirical" --locator "section 2, opening" --stance supports \
  --text "Ownership: drop the illusion of relying on upstream maintainers and take full ownership of our own stack." \
  --artifact-id "xngg-finale-7442867660-section-2"
$K --action add-claim --claim-id "C2" --claim-type "empirical" --locator "section 2, Q1" --stance supports \
  --text "Q1: no new cherry-pick offers; 9/9 non-catalog code PRs self-merged with zero approvals; the chain-reaction cascades are the proof." \
  --artifact-id "xngg-finale-7442867660-section-2"
$K --action add-claim --claim-id "C3" --claim-type "empirical" --locator "section 2, Q2" --stance supports \
  --text "Q2: plugin-first 100%; courtesy queue; git am at a pin; pure-stdlib standalone repos with thin adapters." \
  --artifact-id "xngg-finale-7442867660-section-2"
$K --action add-claim --claim-id "C4" --claim-type "empirical" --locator "section 2, Q3" --stance supports \
  --text "Q3: stop hunting triage-mislabel root causes; absentee governance; #143547 tracks 227 open regressions." \
  --artifact-id "xngg-finale-7442867660-section-2"
$K --action add-claim --claim-id "C5" --claim-type "empirical" --locator "section 2, closing" --stance supports \
  --text "Closing wish: production relief for real people matters more than waiting on a merge button in a 54,000-item backlog." \
  --artifact-id "xngg-finale-7442867660-section-2"
$K --action add-claim --claim-id "C6" --claim-type "decision" --locator "PLAN.md" --stance supports \
  --text "Adopt the whole of section 2 as the elephant and the measured plan; there is no separate bigger elephant; section 1 and the preamble are excluded." \
  --artifact-id "plan-md"
$K --action add-claim --claim-id "C7" --claim-type "identity" --locator "kernel/receipts.json" --stance supports \
  --text "The plan, answer, run record, worker artifact/summary, analysis files, capture, renderer, README, index, evidence files and validation are byte-identified by the sha256 values registered in this ledger." \
  --artifact-id "run-record-md"
$K --action add-claim --claim-id "C8" --claim-type "question" --locator "ANSWER.md" --stance supports \
  --text "The measured answer is staged and word-gated; it posts only on the pair's word, with receipts attached." \
  --artifact-id "answer-md"
$K --action add-claim --claim-id "C9" --claim-type "empirical" --locator "kernel/read-kit-receipt.json" --stance supports \
  --text "The read kit's four-variant envelope ran on this host: GREEN-GREEN-GREEN-RED CONFIRMED, receipt 3ff6aee4…." \
  --artifact-id "read-kit-receipt"
$K --action add-claim --claim-id "C10" --claim-type "decision" --locator "run-record.md" --stance supports \
  --text "All 40 mechanisms fired with observable evidence; none optional, none absent." \
  --artifact-id "run-record-md"

# --- links (acyclic) ---
$K --action link-claims --claim-id "C6" --target-claim-id "C1" --relation "depends_on"
$K --action link-claims --claim-id "C6" --target-claim-id "C2" --relation "depends_on"
$K --action link-claims --claim-id "C6" --target-claim-id "C3" --relation "depends_on"
$K --action link-claims --claim-id "C6" --target-claim-id "C4" --relation "depends_on"
$K --action link-claims --claim-id "C6" --target-claim-id "C5" --relation "depends_on"
$K --action link-claims --claim-id "C7" --target-claim-id "C6" --relation "depends_on"
$K --action link-claims --claim-id "C8" --target-claim-id "C7" --relation "depends_on"
$K --action link-claims --claim-id "C10" --target-claim-id "C7" --relation "depends_on"
$K --action link-claims --claim-id "C10" --target-claim-id "C9" --relation "depends_on"

# --- decision ledger (pre-registered) ---
$K --action record-decision --decision-id "d0" --title "Explore section 2 of the finale" \
  --rationale "The operator named the heading; scope is everything from it through the closing wish. Section 1 and the preamble are out." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d1" --basis-decision-id "d0" \
  --title "Q1: no new cherry-pick offers; #54572 stands as-is" \
  --rationale "Unreviewed self-merges drive chain-reaction regressions faster than external cherry-picks are read." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d2" --basis-decision-id "d0" \
  --title "Q2: plugin-first; courtesy queue; git am at a pin; pure-stdlib repos with thin adapters" \
  --rationale "Stop waiting for permission; decouple the schedule; the can't-do list is the boundary." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d3" --basis-decision-id "d0" \
  --title "Q3: stop hunting triage-mislabel root causes" \
  --rationale "Absentee governance is not a bug fixable from outside; the community tracker and our receipts stand." \
  --status "active" --verdict "positive"
$K --action record-decision --decision-id "d4" --basis-decision-id "d0" \
  --title "A Q&A-only digest of section 2 as the deliverable" \
  --rationale "Three attempts truncated the elephant to its three Q&A bullets and dropped the ownership stance, the cascade record, and the closing wish." \
  --is-negative-result --artifact-id "run-record-md" --status "active" --verdict "negative"
$K --action record-decision --decision-id "d5" --basis-decision-id "d0" \
  --title "Full section 2: ownership stance + Q1/Q2/Q3 + closing wish, all 40 fire, real kernel, whole repo rendered" \
  --rationale "Capture the named source whole before generating; every mechanism fires with observable evidence; gates are executable." \
  --status "active" --verdict "positive"
$K --action transition-decision --decision-id "d4" --status "pruned" --reason "superseded" --superseded-by "d5"
$K --action record-decision --decision-id "d7" --basis-decision-id "d0" \
  --title "A separate bigger elephant as the deliverable" \
  --rationale "The operator's correction: there is no second, bigger elephant; the called-out elephant is the big one and the strategy is already in the comment." \
  --is-negative-result --artifact-id "run-record-md" --status "active" --verdict "negative"
$K --action transition-decision --decision-id "d7" --status "pruned" --reason "superseded" --superseded-by "d5"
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
import hashlib, json, pathlib, sys, datetime
root, kdir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
files = ["PLAN.md","ANSWER.md","README.md","NAVIGATION.md","index.html","run-record.md","capture.md","validation.txt",
         "render_site.py",
         "workers/worker-1/artifact.md","workers/worker-1/summary.md",
         "analysis/spine-and-governance.md","analysis/red-team.md",
         "analysis/instruments-and-generation.md","analysis/holds.md",
         "kernel/evidence/section-2.md",
         "kernel/evidence/hermes_upstream_entropy_and_backlog_20261205.png",
         "kernel/read-kit-receipt.json","kernel/elephant-ceg.json",
         "kernel/elephant-ceg-validation.json","kernel/elephant-decisions.json",
         "kernel/elephant-decisions-validation.json"]
out = {"algorithm":"sha256","generated_at":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"files":{}}
for rel in files:
    out["files"][rel] = hashlib.sha256((root/rel).read_bytes()).hexdigest()
(kdir/"receipts.json").write_text(json.dumps(out, indent=2) + "\n")
print("RECEIPTS WRITTEN", len(out["files"]))
PY
echo "ELEPHANT KERNEL DONE"