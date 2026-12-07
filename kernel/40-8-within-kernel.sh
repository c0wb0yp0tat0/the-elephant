#!/bin/sh
# 40/8 WITHIN THE KERNEL — the composition check as kernel claims.
# Each mechanism's firing is a CLAIM in the ledger, bound to the reply
# artifact. The kernel validates the CEG of the assessment itself.
# In stages: load the kernel, give it the task, run, check.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
REPOS="$(cd "$(dirname "$0")/../.." && pwd)"
ARK="${ARK:-$REPOS/academic-research-kernel/.venv/bin/academic-research-kernel}"
DB="$DIR/40-8-within-kernel-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
STRICT_N="$(python3 "$DIR/40-8-reply-strict.py" 2>/dev/null | sed -n 's/^.*[^0-9]\([0-9][0-9]*\)\/40.*$/\1/p' | head -1)"
STRICT_N="${STRICT_N:-?}"
# F5: the canonical 40/8 source must be intact before any claim is posted.
python3 "$DIR/check-40-8-map.py" >/dev/null
rm -f "$DB"

sha() { sha256sum "$1" | cut -d' ' -f1; }

DROP="${ELEPHANT_DROP:-$(cd "$(dirname "$0")/../../.." && pwd)/drop}"
REPLY="$DROP/rfc143379-20261125-reply-stage/RFC-REPLY-FULL-TREATMENT-20261206.md"

# --- Stage 1: the artifact ---
$K --action register-artifact --artifact-id "reply-full-20261206" --artifact-kind "computation_artifact" \
  --locator "$REPLY" \
  --payload-json "{\"expression\":\"sha256 of the full-treatment RFC reply\",\"result\":\"$(sha "$REPLY")\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"staged_at\":\"$NOW\"}}"

# --- Stage 2: the 40/8 assessment as claims (strict, catalog triggers) ---
# Each claim: mechanism X in family Y FIRES / NOT-FIRES on the reply.
# The kernel's CEG then holds the assessment as a graph, not a script print.

# schema (1/1)
$K --action add-claim --claim-id "m-schema-envelope" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Schema envelope (schema): the reply is a single human comment, not a worker dispatch — the envelope governs workers, not this artifact" \
  --artifact-id "reply-full-20261206"

# schema-governance (3/3)
$K --action add-claim --claim-id "m-two-way-door" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Two-way door (schema-governance): the reply names the pipeline 'supplemental by design' and 'reversible' — the two-way door is the design rule" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-cynefin" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Cynefin context gate (schema-governance): the reply classifies the situation ('a queue with no owner', 'recognition, not denial') before choosing the path" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-rollback-ledger" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Rollback-note debt ledger (schema-governance): the reply names two open sync gaps 'on the record' with status" \
  --artifact-id "reply-full-20261206"

# spine (7/7)
$K --action add-claim --claim-id "m-context-sensing" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Context sensing (spine): the reply sits with the live record before choosing the answer's shape" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-optionality" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Optionality (spine): the reply keeps the cherry-pick 'ready inside for the merge' and the pipeline 'supplemental' — options held open" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-calibration" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Calibration ledger (spine): the reply's numbers are receipts and the commitments are 'as decisions'" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-failure-triage" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Failure-type triage (spine): the reply names the E8 conflict and the two sync gaps as open, not smoothed" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-red-team" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Red team (spine): the reply carries the contradiction edge (triage stamp vs thread reality) and the falsifier/discriminator" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-double-loop" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Double-loop escalation (spine): the triage bot stamping the RFC itself is the same failure class (absentee governance) recurs and escalated" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-base-rate" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Base-rate sharpening (spine): the reply cites the base rates (9/9 self-merges, 60,600 closed-unmerged) as the calibration" \
  --artifact-id "reply-full-20261206"

# hold (14/16)
$K --action add-claim --claim-id "m-standardize" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Standardize and hold (hold): the reply names the shape ('the shape we will build to')" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-poka-yoke" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Poka-Yoke (hold): the reply names the lock-order rule ('never the reverse') and the guard" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-transactive" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Transactive memory (hold): the reply routes expertise — kvnloo found the way, xngg1021 named the elephant, 3oltan-seo holds the field" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-team-models" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Team mental models (hold): the reply aligns the room on the elephant and the Q1/Q2/Q3 disposition" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-pre-mortem" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Pre-mortem (hold): the reply states 'if the human never gets to a batch, the issue is exactly where it was' — the failure case examined before the decision" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-a3" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "A3 (hold): the reply is structured — record, receipts, asks answered in order" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-kata" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Improvement Kata (hold): the reply commits to 'updates will be receipts, not promises' — the cycle is declared, not yet repeated" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-toc" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Theory of Constraints (hold): the reply names the bottleneck explicitly — 'the only bottleneck in the system remains the one that already existed'" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-lean-flow" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Lean Flow/JIT/Andon (hold): the reply describes the pipeline as 'never a gate' with defects as visible receipts" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-ooda" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "OODA (hold): the reply observes (the record), orients (recognition), decides (Q1/Q2/Q3), acts (the conversions)" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-lean-startup" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Lean Startup (hold): the reply names the pilot and the contour — the field experiment is the validation, declared" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-senge" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Senge learning organization (hold): the reply names the self-referential loop and the substrate" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-psych-safety" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Psychological safety (hold): the reply thanks the room for patience and names its own silence honestly" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-retro" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "Retrospective/Prime Directive (hold): the reply is itself the retrospective — the silence, the deadlock, the work, without blame" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-okrs" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "OKRs (hold): the reply states the commitments as decisions with dates (Q3, January 1)" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-twi" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "TWI Job Instruction (hold): the reply names the shape so it can be repeated — 'the shape of everything we build next'" \
  --artifact-id "reply-full-20261206"

# optional (1/3)
$K --action add-claim --claim-id "m-3-prong" --claim-type "fact" \
  --locator "$REPLY" --stance "supports" \
  --text "3-prong envelope (optional): the reply answers the three questions (Q1/Q2/Q3) — the envelope is the structure" \
  --artifact-id "reply-full-20261206"

# --- Stage 3: the honest NOT-FIRED claims (14) — the kernel holds them too ---
$K --action add-claim --claim-id "m-composition" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Composition check (verification): NOT-FIRED by the reply — the check is what is happening now, not in the reply" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-meta-review" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Meta-review (verification): NOT-FIRED — the reply declares 'updates will be receipts' but no verification cadence" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-src" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "SRC Check S/T (verification): NOT-FIRED — no rollback note or cadence edit in the reply" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-cadenced" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Consolidated cadenced event (verification): NOT-FIRED — the reply is a one-time measured answer, not a cadenced event" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-dispatch" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Schema-primed dispatch (orchestration): NOT-FIRED — the dispatch is the pipeline's, not this comment's" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-orchestrator" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Specialized orchestrator (orchestration): NOT-FIRED — the orchestrator is the design, not fired by a comment" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-fold" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Single-writer fold (pipeline): NOT-FIRED — the fold is the pipeline's design, not fired by a comment" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-fidelity" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Full-fidelity pipeline (pipeline): NOT-FIRED — the pipeline is described, not executed here" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-multi-arm" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Mode-frame multi-arm (generation): NOT-FIRED by the reply — the multi-arm was the work (WASI cross-check), reported here" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-probe" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Unaligned discovery probe (generation): NOT-FIRED by the reply — the probe is the pilot's, declared" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-run-feedback" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Run-level feedback (optional): NOT-FIRED — feedback is carried, not fired here" \
  --artifact-id "reply-full-20261206"

$K --action add-claim --claim-id "m-synthesis" --claim-type "fact" \
  --locator "$REPLY" --stance "qualifies" \
  --text "Multi-arm cold-held synthesis (optional): NOT-FIRED — the synthesis was the work, reported" \
  --artifact-id "reply-full-20261206"

# --- Stage 4: the composition decision ---
$K --action record-decision --decision-id "d1" \
  --title "The reply fires $STRICT_N/40 mechanisms measured by the strict cross-check; the rest fire in the work it reports, not in the comment" \
  --rationale "Strict reading against CATALOG.md triggers: a report of a run does not fire the run's mechanisms; the two claims are stated separately" \
  --status "active" --verdict "positive"

# --- Stage 5: export + validate (the kernel checks its own assessment) ---
$K --action export-ceg --output "$DIR/40-8-within-kernel-ceg.json"
$K --action export-decisions --output "$DIR/40-8-within-kernel-decisions.json"
CEG_VALID=$($K --action validate-ceg | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")
DEC_VALID=$($K --action validate-decisions | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")

echo "CEG valid: $CEG_VALID"
echo "Decisions valid: $DEC_VALID"
if [ "$CEG_VALID" = "True" ] && [ "$DEC_VALID" = "True" ]; then
  echo "40/8 WITHIN KERNEL: PASS — $STRICT_N/40 fired by the reply, the rest fired by the work it reports"
  exit 0
else
  echo "40/8 WITHIN KERNEL: FAIL"
  exit 1
fi
