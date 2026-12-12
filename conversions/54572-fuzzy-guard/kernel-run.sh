#!/bin/sh
# CONVERSION #54572 — kernel processing for the fuzzy-guard plugin conversion.
# The conversion is a computation artifact: claims bound to evidence (issue,
# PR, test run), decisions recorded, CEG + decision ledger validated.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$DIR/../.." && pwd)"
WS="$(cd "$ROOT/.." && pwd)"
ARK="${ARK:-$WS/academic-research-kernel/.venv/bin/academic-research-kernel}"
# A rerun creates a new bundle. Never overwrite the observed conversion pair.
OUT=${ARK_OUTPUT_DIR:-$DIR/runs}
mkdir -p "$OUT"
STAGE=$(mktemp -d "$OUT/.ark-stage.XXXXXXXX")
trap 'rm -rf "$STAGE"' 0
trap 'exit 1' HUP INT TERM
DB="$STAGE/conversion-54572-ledger.db"
k() { "$ARK" ledger --db "$DB" "$@"; }
NOW="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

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
TESTS_COUNT=$(printf '%s' "$TESTS_SUMMARY" | python3 -c 'import re,sys; m=re.search(r"\b(\d+) passed\b",sys.stdin.read().splitlines()[-1]); sys.exit("unmeasured pytest result") if not m else print(m[1])')

# Core sha computed ONCE into a variable — a failing substitution must abort
# (set -e does not see a failure swallowed inside --payload-json arguments).
CORE_SHA="$(sha "$CONV/fuzzy_guard_core.py")" || { echo "sha failed: cannot record the artifact" >&2; exit 1; }

# --- 1. The conversion artifact ---
k --action register-artifact --artifact-id "conv-54572" --artifact-kind "computation_artifact" \
  --locator "conversions/54572-fuzzy-guard" \
  --payload-json "{\"expression\":\"sha256 of the fuzzy-guard conversion core\",\"result\":\"$CORE_SHA\",\"verified\":true,\"backend\":\"sha256sum\",\"inputs\":{\"tests\":\"$TESTS_COUNT\",\"core_sha\":\"$CORE_SHA\"}}"

# --- 2. Evidence receipts ---
k --action register-artifact --artifact-id "issue-54572" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/issues/54572" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What is the bug?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"issue 54572\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"full body\"}],\"claims\":[{\"claim\":\"patch tool replace mode can edit the wrong region when old_string is not an exact match\",\"evidence_type\":\"full_text\",\"source\":\"54572\",\"locator\":\"body\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

k --action register-artifact --artifact-id "pr-54575" --artifact-kind "evidence_receipt" \
  --locator "https://github.com/NousResearch/hermes-agent/pull/54575" \
  --payload-json "{\"schema_version\":\"1.0\",\"query\":\"What is the fix?\",\"identifiers\":{\"doi\":null,\"arxiv_id\":null,\"openalex_id\":null,\"pmid\":null},\"sources\":[{\"source\":\"PR 54575\",\"queried_at\":\"$NOW\",\"status\":\"ok\",\"coverage\":\"diff\"}],\"claims\":[{\"claim\":\"reject wrong-region matches in the fuzzy edit fallback via a 0.90 content-similarity floor\",\"evidence_type\":\"full_text\",\"source\":\"54575\",\"locator\":\"tools/fuzzy_match.py\",\"support_status\":\"supported\"}],\"generated_at\":\"$NOW\"}"

# --- 3. The conversion's claims ---
k --action add-claim --claim-id "c1" --claim-type "fact" \
  --locator "conversions/54572-fuzzy-guard/fuzzy_guard_core.py" --stance "supports" \
  --text "The wrong-region patch bug exists and is fixed by a content-similarity floor" \
  --artifact-id "issue-54572"

k --action add-claim --claim-id "c2" --claim-type "fact" \
  --locator "conversions/54572-fuzzy-guard/fuzzy_guard_core.py" --stance "supports" \
  --text "The fix is extracted as a pure-stdlib core with a thin adapter, per the Q2 workflow" \
  --artifact-id "pr-54575"

k --action add-claim --claim-id "c3" --claim-type "fact" \
  --locator "conversions/54572-fuzzy-guard/test_fuzzy_guard.py" --stance "supports" \
  --text "The conversion cold test run reported $TESTS_COUNT passed" \
  --artifact-id "conv-54572"

# --- 4. Decisions ---
k --action record-decision --decision-id "d1" \
  --title "Convert issue 54572 into a standalone plugin" \
  --rationale "The fix exists (PR 54575) but is closed-unmerged; the Q2 workflow converts it so users get relief without upstream" \
  --status "active" --verdict "positive"

k --action record-decision --decision-id "d2" \
  --title "Credit the issue author and the PR author" \
  --rationale "No-credit invariant: the conversion names MaxFreedomPollard (issue) and the PR author (fix)" \
  --status "active" --verdict "positive"

# Validate the exact staged bytes, then publish the database and both exports together.
k --action validate-ceg > "$STAGE/conversion-54572-validation.json"
k --action validate-decisions > "$STAGE/conversion-54572-decisions-validation.json"
k --action export-ceg --output "$STAGE/conversion-54572-ceg.json"
k --action export-decisions --output "$STAGE/conversion-54572-decisions.json"
ARK_BIN=$(command -v "$ARK")
ARK_PYTHON=${ARK_PYTHON:-$(dirname "$ARK_BIN")/python}
[ -x "$ARK_PYTHON" ] || { echo "Set ARK_PYTHON to the ARK environment's Python" >&2; exit 1; }
"$ARK_PYTHON" - "$STAGE" <<'PY'
from pathlib import Path
from importlib.metadata import version
import hashlib, json, sys
from academic_research_kernel.state_db import validate_schema, validate_ceg_semantics, validate_decision_ledger_semantics
if version('academic-research-kernel') != '3.1.0':
    sys.exit('requires ARK 3.1.0')
stage = Path(sys.argv[1])
g, d = [(stage / ('conversion-54572-' + suffix + '.json')).read_bytes() for suffix in ('ceg','decisions')]
for report in (stage / 'conversion-54572-validation.json', stage / 'conversion-54572-decisions-validation.json'):
    if json.loads(report.read_bytes()).get('valid') is not True:
        sys.exit(f'{report.name}: authoritative database failed validation')
graph = json.loads(g)
facts = validate_ceg_semantics(graph)
errors = list(validate_schema(graph, 'claim-evidence-graph.schema.json')) + facts['semantic_errors'] + facts['dangling_edges'] + list(validate_decision_ledger_semantics(json.loads(d)))
if errors:
    sys.exit(str(errors))
name = 'conversion-54572-' + hashlib.sha256(g + b'\0' + d).hexdigest()
target = stage.with_name(name)
stage.rename(target)
print('Validated conversion bundle:', target)
PY
