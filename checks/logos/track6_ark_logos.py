#!/usr/bin/env python3
"""Track 6: ARK + Logos Cross-Verification — Anchor Freshness (CI version)."""
import sys, json
sys.path.insert(0, '/home/runner/work/ark-adapter/logos-formal-kernel')

from logos_engine import (
    json_ast, portable_receipts as receipts,
    Var, Const, Exists, ForAll, Atom, And, Or, Not, Implies,
)

print("TRACK 6: ARK + Logos Cross-Verification — Anchor Freshness")
print("=" * 60)

x_mem = Var("m", "MemoryFile")

R1 = ForAll("m", "MemoryFile",
    Implies(Atom("is_memory_file", (x_mem,)),
        And(Implies(Atom("manual_refresh", (x_mem,)), Atom("safety_miss", (x_mem,))),
            Implies(Atom("automatic_refresh", (x_mem,)), Atom("safety_floor", (x_mem,))))))

R2 = ForAll("m", "MemoryFile",
    Implies(Atom("is_memory_file", (x_mem,)),
        And(Implies(Atom("is_handoff", (x_mem,)), Atom("manual_ok", (x_mem,))),
            Implies(Not(Atom("is_handoff", (x_mem,))), Atom("automatic_required", (x_mem,))))))

R3 = ForAll("m", "MemoryFile",
    Implies(Atom("is_memory_file", (x_mem,)),
        And(Implies(Atom("index_only_check", (x_mem,)), Atom("false_clean", (x_mem,))),
            Implies(Atom("chain_head_check", (x_mem,)), Atom("true_result", (x_mem,))))))

R4 = ForAll("m", "MemoryFile",
    Implies(Atom("is_memory_file", (x_mem,)),
        Implies(Atom("is_stale", (x_mem,)),
            Or(Atom("derive_repair", (x_mem,)), Atom("fail_loud", (x_mem,))))))

R5 = ForAll("m", "MemoryFile",
    Implies(Atom("is_memory_file", (x_mem,)),
        And(Implies(And(Atom("is_enrichment", (x_mem,)),
                         Atom("benefit_exceeds_overhead", (x_mem,))),
                    Atom("good_fix", (x_mem,))),
            Implies(And(Atom("is_enrichment", (x_mem,)),
                         Not(Atom("benefit_exceeds_overhead", (x_mem,)))),
                    Atom("over_enrichment", (x_mem,))))))

# C1: manual → miss
C1 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)), Atom("manual_refresh", (x_mem,))),
            Atom("safety_miss", (x_mem,))))
ch1 = {"premises": [json_ast.formula_to_dict(R1)], "conclusion": json_ast.formula_to_dict(C1)}
r1 = receipts.issue(ch1)
v1 = receipts.verify(ch1, receipts.loads(receipts.dumps(r1)))
print(f"1. Manual→miss: {v1['verdict']}")

# C2: handoff → manual OK
C2 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)), Atom("is_handoff", (x_mem,))),
            Atom("manual_ok", (x_mem,))))
ch2 = {"premises": [json_ast.formula_to_dict(R2)], "conclusion": json_ast.formula_to_dict(C2)}
r2 = receipts.issue(ch2)
v2 = receipts.verify(ch2, receipts.loads(receipts.dumps(r2)))
print(f"2. Handoff→manual OK: {v2['verdict']}")

# C3: index-only → false clean
C3 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)), Atom("index_only_check", (x_mem,))),
            Atom("false_clean", (x_mem,))))
ch3 = {"premises": [json_ast.formula_to_dict(R3)], "conclusion": json_ast.formula_to_dict(C3)}
r3 = receipts.issue(ch3)
v3 = receipts.verify(ch3, receipts.loads(receipts.dumps(r3)))
print(f"3. Index-only→false clean: {v3['verdict']}")

# C4: stale → repair OR fail loud
C4 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)), Atom("is_stale", (x_mem,))),
            Or(Atom("derive_repair", (x_mem,)), Atom("fail_loud", (x_mem,)))))
ch4 = {"premises": [json_ast.formula_to_dict(R4)], "conclusion": json_ast.formula_to_dict(C4)}
r4 = receipts.issue(ch4)
v4 = receipts.verify(ch4, receipts.loads(receipts.dumps(r4)))
print(f"4. Stale→repair/loud: {v4['verdict']}")

# C5: enrichment good
C5 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)),
                And(Atom("is_enrichment", (x_mem,)), Atom("benefit_exceeds_overhead", (x_mem,)))),
            Atom("good_fix", (x_mem,))))
ch5 = {"premises": [json_ast.formula_to_dict(R5)], "conclusion": json_ast.formula_to_dict(C5)}
r5 = receipts.issue(ch5)
v5 = receipts.verify(ch5, receipts.loads(receipts.dumps(r5)))
print(f"5. Enrichment good: {v5['verdict']}")

# C6: enrichment over
C6 = ForAll("m", "MemoryFile",
    Implies(And(Atom("is_memory_file", (x_mem,)),
                And(Atom("is_enrichment", (x_mem,)), Not(Atom("benefit_exceeds_overhead", (x_mem,))))),
            Atom("over_enrichment", (x_mem,))))
ch6 = {"premises": [json_ast.formula_to_dict(R5)], "conclusion": json_ast.formula_to_dict(C6)}
r6 = receipts.issue(ch6)
v6 = receipts.verify(ch6, receipts.loads(receipts.dumps(r6)))
print(f"6. Enrichment over: {v6['verdict']}")

results = {
    'check1_manual_is_miss': {'verdict': v1['verdict']},
    'check2_handoff_rule': {'verdict': v2['verdict']},
    'check3_checker_rule': {'verdict': v3['verdict']},
    'check4_repair_rule': {'verdict': v4['verdict']},
    'check5_enrichment_good': {'verdict': v5['verdict']},
    'check6_enrichment_over': {'verdict': v6['verdict']},
    'all_entailed': all(v['verdict'] == 'ENTAILED' for v in [v1,v2,v3,v4,v5,v6]),
}
with open('/home/runner/work/ark-adapter/ark-adapter/checks/logos/combos/track6_ark_logos_crossverify.json', 'w') as f:
    json.dump(results, f, indent=2)
print(f"\nAll 6 checks ENTAILED: {results['all_entailed']}")
print("TRACK 6 COMPLETE")
