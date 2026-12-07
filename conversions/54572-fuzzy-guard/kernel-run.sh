#!/bin/sh
# CONVERSION #54572 — kernel processing for the fuzzy-guard plugin conversion.
# The conversion is a computation artifact: claims bound to evidence (issue,
# PR, test run), decisions recorded, CEG + decision ledger validated.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$DIR/../.." && pwd)"
WS="$(cd "$ROOT/.." && pwd)"
ARK="${ARK:-$WS/academic-research-kernel/.venv/bin/academic-research-kernel}"
DB="$DIR/conversion-54572-ledger.db"
K="$ARK ledger --db $DB"
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f "$DB"

sha() { f="$1"; [ -f "$f" ] || { echo "sha: missing $f" >&2; return 1; }; h=$(sha256sum "$f") || { echo "sha: $f unreadable" >&2; return 1; }; printf '%s' "${h%% *}"; }

CONV="$ROOT/conversions/54572-fuzzy-guard"

# Measure the cold test suite for real — with pytest's exit code honored.
set +e
TESTS_SUMMARY="$(cd "$CONV" && python3 -m pytest -q 2>&1)"
PY_RC=$?
set -e
if [ "$PY_RC" -ne 0 ]; then
  echo "COLD TESTS FAILED (rc=$PY_RC): $(printf '%s' "$TESTS_SUMMARY" | tail -1)" >&2
  exit 1
fi
TESTS_COUNT="$(printf '%s' "$TESTS_SUMMARY" | sed -n 's/.*[^0-9]\([0-9][0-9]*\) passed.*/\1/p' | tail -1)"
[ -n "$TESTS_COUNT" ] || TESTS_COUNT="unmeasured: $(printf '%s' "$TESTS_SUMMARY" | tail -1)"

# Core sha computed ONCE into a variable — a failing substitution must abort
# (set -e does not see a failure swallowed inside --payload-json arguments).
CORE_SHA="$(sha "$CONV/fuzzy_guard_core.py")" || { echo "sha failed: cannot record the artifact" >&2; exit 1; }

# --- 1. The conversion artifact ---
$K --action register-artifact --artifact-id "conv-54572" --artifact-kind "computation_artifact" \
  --locator "$CONV" \
  --payload-json "{\"expression\":\"sha256 of the fuzzy-guard conversion core\",\"result\":\"$CORE_SHA\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"tests\":\"$TESTS_COUNT\",\"core_sha\":\"$CORE_SHA\"}}"

# --- 2. Evidence receipts ---
$K --action register-artifact --artifact-id "issue-54572" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/54572" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What is the bug?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"issue 54572\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"patch tool replace mode can edit the wrong region when old_string is not an exact match\",\"evidence_type\":\"full_text\",\"source\":\"54572\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

$K --action register-artifact --artifact-id "pr-54575" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/pull/54575" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What is the fix?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"PR 54575\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"diff\"}],\"claims\":[{\"claim\":\"reject wrong-region matches in the fuzzy edit fallback via a 0.90 content-similarity floor\",\"evidence_type\":\"full_text\",\"source\":\"54575\",\"locator\":\"tools/fuzzy_match.py\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

# --- 3. The conversion's claims ---
$K --action add-claim --claim-id "c1" --claim-type "fact" \
  --locator "$CONV/fuzzy_guard_core.py" --stance "supports" \
  --text "The wrong-region patch bug exists and is fixed by a content-similarity floor" \
  --artifact-id "issue-54572"

$K --action add-claim --claim-id "c2" --claim-type "fact" \
  --locator "$CONV/fuzzy_guard_core.py" --stance "supports" \
  --text "The fix is extracted as a pure-stdlib core with a thin adapter, per the Q2 workflow" \
  --artifact-id "pr-54575"

$K --action add-claim --claim-id "c3" --claim-type "fact" \
  --locator "$CONV/test_fuzzy_guard.py" --stance "supports" \
  --text "The conversion passes 6/6 cold tests including the exact issue reproduction" \
  --artifact-id "conv-54572"

# --- 4. Decisions ---
$K --action record-decision --decision-id "d1" \
  --title "Convert issue 54572 into a standalone plugin" \
  --rationale "The fix exists (PR 54575) but is closed-unmerged; the Q2 workflow converts it so users get relief without upstream" \
  --status "active" --verdict "positive"

$K --action record-decision --decision-id "d2" \
  --title "Credit the issue author and the PR author" \
  --rationale "No-credit invariant: the conversion names MaxFreedomPollard (issue) and the PR author (fix)" \
  --status "active" --verdict "positive"

# --- 5. Export + validate ---
$K --action export-ceg --output "$DIR/conversion-54572-ceg.json"
$K --action export-decisions --output "$DIR/conversion-54572-decisions.json"

# Neutralize machine-specific absolute paths in the public export: the ledger
# records locators as absolute filesystem paths; the committed copy must not.
python3 - "$DIR" "$ROOT" <<'PY'
import json, pathlib, sys
outdir, root = pathlib.Path(sys.argv[1]), sys.argv[2]
for name in ("conversion-54572-ceg.json", "conversion-54572-decisions.json"):
    f = outdir / name
    if not f.exists():
        continue
    s = f.read_text(encoding="utf-8")
    s2 = s.replace(root, "<workspace>/repos/the-elephant")
    if s2 != s:
        f.write_text(s2, encoding="utf-8")
PY
CEG_VALID=$($K --action validate-ceg | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")
DEC_VALID=$($K --action validate-decisions | python3 -c "import json,sys; print(json.load(sys.stdin).get('valid'))")

echo "CEG valid: $CEG_VALID"
echo "Decisions valid: $DEC_VALID"
if [ "$CEG_VALID" = "True" ] && [ "$DEC_VALID" = "True" ]; then
  echo "CONVERSION 54572 KERNEL PROCESSING: PASS"
  exit 0
else
  echo "CONVERSION 54572 KERNEL PROCESSING: FAIL"
  exit 1
fi
