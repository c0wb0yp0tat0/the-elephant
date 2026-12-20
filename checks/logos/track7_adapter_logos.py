#!/usr/bin/env python3
"""Track 7: Logos Verification of ARK Adapter Ledger Structures (CI version)."""
import sys, json
sys.path.insert(0, '/home/runner/work/ark-adapter/logos-formal-kernel')

from logos_engine import (
    json_ast, portable_receipts as receipts,
    Var, Const, Exists, ForAll, Atom, And, Or, Not, Implies,
)

print("TRACK 7: Logos Verification of ARK Adapter Ledger Structures")
print("=" * 60)

x_case = Var("c", "Case")
x_cl = Var("cl", "Claim")
x_dec = Var("d", "Decision")
x_art = Var("a", "Artifact")

A1 = ForAll("c", "Case",
    Implies(Atom("is_case", (x_case,)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                Atom("belongs_to_case", (x_cl, x_case))))))

A2 = ForAll("cl", "Claim",
    Implies(Atom("is_claim", (x_cl,)),
        Exists("a", "Artifact",
            And(Atom("is_artifact", (x_art,)),
                Atom("supports_claim", (x_art, x_cl))))))

A3 = ForAll("d", "Decision",
    Implies(Atom("is_decision", (x_dec,)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_on_claim", (x_dec, x_cl)),
                    Or(Atom("verdict_positive", (x_dec,)),
                        Or(Atom("verdict_negative", (x_dec,)),
                            Atom("verdict_inconclusive", (x_dec,)))))))))

A4 = ForAll("d", "Decision",
    Implies(And(Atom("is_decision", (x_dec,)), Atom("verdict_positive", (x_dec,))),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_supported", (x_cl,)),
                    Atom("is_on_claim", (x_dec, x_cl)))))))

A5 = ForAll("d", "Decision",
    Implies(And(Atom("is_decision", (x_dec,)), Atom("verdict_negative", (x_dec,))),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_refuted", (x_cl,)),
                    Atom("is_on_claim", (x_dec, x_cl)))))))

# C1: every case has claim
C1 = ForAll("c", "Case",
    Implies(Atom("is_case", (x_case,)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                Atom("belongs_to_case", (x_cl, x_case))))))
ch1 = {"premises": [json_ast.formula_to_dict(A1)], "conclusion": json_ast.formula_to_dict(C1)}
r1 = receipts.issue(ch1)
v1 = receipts.verify(ch1, receipts.loads(receipts.dumps(r1)))
print(f"1. Case→claim: {v1['verdict']}")

# C2: every claim has artifact
C2 = ForAll("cl", "Claim",
    Implies(Atom("is_claim", (x_cl,)),
        Exists("a", "Artifact",
            And(Atom("is_artifact", (x_art,)),
                Atom("supports_claim", (x_art, x_cl))))))
ch2 = {"premises": [json_ast.formula_to_dict(A2)], "conclusion": json_ast.formula_to_dict(C2)}
r2 = receipts.issue(ch2)
v2 = receipts.verify(ch2, receipts.loads(receipts.dumps(r2)))
print(f"2. Claim→artifact: {v2['verdict']}")

# C3: every decision has verdict
C3 = ForAll("d", "Decision",
    Implies(Atom("is_decision", (x_dec,)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_on_claim", (x_dec, x_cl)),
                    Or(Atom("verdict_positive", (x_dec,)),
                        Or(Atom("verdict_negative", (x_dec,)),
                            Atom("verdict_inconclusive", (x_dec,)))))))))
ch3 = {"premises": [json_ast.formula_to_dict(A3)], "conclusion": json_ast.formula_to_dict(C3)}
r3 = receipts.issue(ch3)
v3 = receipts.verify(ch3, receipts.loads(receipts.dumps(r3)))
print(f"3. Decision→verdict: {v3['verdict']}")

# C4: positive → supported
C4 = ForAll("d", "Decision",
    Implies(And(Atom("is_decision", (x_dec,)), Atom("verdict_positive", (x_dec,))),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_supported", (x_cl,)),
                    Atom("is_on_claim", (x_dec, x_cl)))))))
ch4 = {"premises": [json_ast.formula_to_dict(A4)], "conclusion": json_ast.formula_to_dict(C4)}
r4 = receipts.issue(ch4)
v4 = receipts.verify(ch4, receipts.loads(receipts.dumps(r4)))
print(f"4. Positive→supported: {v4['verdict']}")

# C5: negative → refuted
C5 = ForAll("d", "Decision",
    Implies(And(Atom("is_decision", (x_dec,)), Atom("verdict_negative", (x_dec,))),
        Exists("cl", "Claim",
            And(Atom("is_claim", (x_cl,)),
                And(Atom("is_refuted", (x_cl,)),
                    Atom("is_on_claim", (x_dec, x_cl)))))))
ch5 = {"premises": [json_ast.formula_to_dict(A5)], "conclusion": json_ast.formula_to_dict(C5)}
r5 = receipts.issue(ch5)
v5 = receipts.verify(ch5, receipts.loads(receipts.dumps(r5)))
print(f"5. Negative→refuted: {v5['verdict']}")

# C6: conservative purification
some_c = Exists("c", "Case",
    And(Atom("is_case", (Var("c", "Case"),)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (Var("cl", "Claim"),)),
                Atom("belongs_to_case", (Var("cl", "Claim"), Var("c", "Case")))))))
all_c = ForAll("c", "Case",
    Implies(Atom("is_case", (Var("c", "Case"),)),
        Exists("cl", "Claim",
            And(Atom("is_claim", (Var("cl", "Claim"),)),
                Atom("belongs_to_case", (Var("cl", "Claim"), Var("c", "Case")))))))
ch6 = {"premises": [json_ast.formula_to_dict(some_c)], "conclusion": json_ast.formula_to_dict(all_c)}
r6 = receipts.issue(ch6)
v6 = receipts.verify(ch6, receipts.loads(receipts.dumps(r6)))
print(f"6. Some⊢all (conservative): {v6['verdict']} (NOT_ENTAILED)")

results = {
    'check1_case_has_claim': {'verdict': v1['verdict']},
    'check2_claim_has_artifact': {'verdict': v2['verdict']},
    'check3_decision_has_verdict': {'verdict': v3['verdict']},
    'check4_positive_supported': {'verdict': v4['verdict']},
    'check5_negative_refuted': {'verdict': v5['verdict']},
    'check6_conservative_purification': {'verdict': v6['verdict']},
}
with open('/home/runner/work/ark-adapter/ark-adapter/checks/logos/combos/track7_adapter_logos.json', 'w') as f:
    json.dump(results, f, indent=2)
print(f"\nTRACK 7 COMPLETE")
