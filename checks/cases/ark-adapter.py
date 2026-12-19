"""The ARK case adapter: one case = one ledger, the #25 byte gate last; a mutated export is refused."""
import json
from pathlib import Path
import sys
import tempfile


def observe(root, normal):
    root = Path(root)
    sys.path.insert(0, str(root))
    try:
        from kernel import ark_adapter as A
    except Exception:
        return False  # base / withdrawn trees do not carry the adapter

    with tempfile.TemporaryDirectory() as td:
        db = Path(td) / 'case.db'
        A.case_new(db, 'probe')
        A.case_receipt(db, 'P-1', {'x': 1})
        A.case_claim(db, 'p-1', 'The receipt P-1 records x=1.', 'P-1')
        A.case_decision(db, 'd1', 'probe decision', 'probe')
        valid = A.case_validate(db)['valid']
        prefix = Path(td) / 'case'
        A.case_export(db, prefix)
        ceg = Path(str(prefix) + '-ceg.json')
        dec = Path(str(prefix) + '-decisions.json')
        accepted = A.case_bytes_check(ceg, dec, root)['bytes_ok']
        doc = json.loads(ceg.read_text())
        doc['claims'][0]['text'] += ' (mutated)'
        ceg.write_text(json.dumps(doc))
        refused = not A.case_bytes_check(ceg, dec, root)['bytes_ok']
    if normal:
        return bool(valid and accepted and refused)
    return bool(valid and refused)


if __name__ == '__main__':
    repo, case, mode = sys.argv[1:]
    passed = observe(Path(repo).resolve(), mode == 'allow')
    print(json.dumps({'case': case, 'mode': mode, 'passed': passed}, sort_keys=True))
    raise SystemExit(0 if passed else 1)
