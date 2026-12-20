#!/usr/bin/env python3
"""Track 8: Triple Verification (CI version — logos only)."""
import sys, json
sys.path.insert(0, '/home/runner/work/ark-adapter/logos-formal-kernel')

from logos_engine import (
    json_ast, portable_receipts as receipts,
    Var, Const, Exists, ForAll, Atom, And, Or, Not, Implies,
)

print("TRACK 8: Triple Verification (Logos component)")
print("=" * 60)

t = Var("t", "Test")

is_test_atom = Atom("is_test", (t,))
runs_with_atom = Atom("runs_with", (t, Const("3.3.0", "ARKVersion")))
passes_atom = Atom("passes", (t,))

FC = ForAll("t", "Test",
    Implies(is_test_atom, Implies(runs_with_atom, passes_atom)))

# Check 1: FC entails itself
C1 = ForAll("t", "Test",
    Implies(And(is_test_atom, runs_with_atom), passes_atom))
ch1 = {"premises": [json_ast.formula_to_dict(FC)], "conclusion": json_ast.formula_to_dict(C1)}
r1 = receipts.issue(ch1)
v1 = receipts.verify(ch1, receipts.loads(receipts.dumps(r1)))
print(f"1. FC entails itself: {v1['verdict']}")

# Check 2: conservative purification
inner = And(runs_with_atom, passes_atom)
some = Exists("t", "Test", And(is_test_atom, inner))
all_f = ForAll("t", "Test",
    Implies(And(is_test_atom, runs_with_atom), passes_atom))
ch2 = {"premises": [json_ast.formula_to_dict(some)], "conclusion": json_ast.formula_to_dict(all_f)}
r2 = receipts.issue(ch2)
v2 = receipts.verify(ch2, receipts.loads(receipts.dumps(r2)))
print(f"2. Some⊢all (conservative): {v2['verdict']} (NOT_ENTAILED)")

results = {
    'structural_check': {'verdict': v1['verdict']},
    'conservative_purification': {'verdict': v2['verdict']},
    'logos_verified': v1['verdict'] == 'ENTAILED' and v2['verdict'] != 'ENTAILED',
}
with open('/home/runner/work/ark-adapter/ark-adapter/checks/logos/combos/track8_triple_verify.json', 'w') as f:
    json.dump(results, f, indent=2)
print(f"\nTRACK 8 COMPLETE")
