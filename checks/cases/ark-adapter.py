"""The ARK case adapter is present: one case = one ledger, and the #25 byte gate is the last step."""
import json
from pathlib import Path
import sys


def observe(root, normal):
    root = Path(root)
    adapter = root / 'kernel' / 'ark_adapter.py'
    suite = root / 'checks' / 'suites' / 'ark_adapter.json'
    if not adapter.is_file() or not suite.is_file():
        return False  # base / withdrawn trees do not carry the adapter
    src = adapter.read_text(encoding='utf-8')
    tokens = ('def case_new', 'def case_receipt', 'def case_claim', 'def case_decision',
              'def case_validate', 'def case_export', 'def case_bytes_check',
              'from kernel import ark', 'validate_bytes', '"ledger"', '--db')
    if not all(t in src for t in tokens):
        return False
    block = json.loads(suite.read_text())
    return sorted(block.get('tests', {}).get('checks.test_ark_adapter', [])) == [
        'test_bytes_gate_passes', 'test_bytes_gate_refutes_mutated_export',
        'test_bytes_gate_refuses_non_raising_failure', 'test_case_roundtrip']


if __name__ == '__main__':
    repo, case, mode = sys.argv[1:]
    passed = observe(Path(repo).resolve(), mode == 'allow')
    print(json.dumps({'case': case, 'mode': mode, 'passed': passed}, sort_keys=True))
    raise SystemExit(0 if passed else 1)
