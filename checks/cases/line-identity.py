"""Only a change in the stack location may reuse the first repair."""
import json
from pathlib import Path
import sys


def observe(root, allow):
    sys.path.insert(0, str(root / 'proto'))
    from fams.index import FailureIndex

    index = FailureIndex()
    original = 'ValueError: production line 12 stopped at job.py:4'
    index.add(original, 'repair 12', 'local', 'L12')
    moved = original.replace(':4', ':9')
    if [r['ref'] for r in index.search(moved)] != ['L12']:
        return False
    if allow:
        return True
    if index.search(moved.replace('12', '33')):
        return False
    for message in ('rejected order at line 12 of invoice.csv', 'input.csv, line 12',
                    'rejected order at line 12 of invoice.csv at job.py:4',
                    'input.jsonl, line 12\n  File "job.py", line 4, in load'):
        idx = FailureIndex()
        first = 'ValueError: ' + message
        second = first.replace('line 12', 'line 19')
        idx.add(first, 'repair 12', 'local', 'L12')
        if idx.search(second) or idx.add_if_unique(second, 'repair 19', 'local', 'L19'):
            return False
        query = second.replace(':4', ':9').replace('line 4,', 'line 9,')
        if [r['ref'] for r in idx.search(query)] != ['L19']:
            return False
    frame = 'Traceback (most recent call last):\n  File "bin/job", line 4, in main\nValueError: bad'
    idx = FailureIndex()
    idx.add(frame, 'repair', 'local', 'entry')
    return [r['ref'] for r in idx.search(frame.replace('line 4', 'line 9'))] == ['entry']


if __name__ == '__main__':
    repo, case, mode = sys.argv[1:]
    passed = observe(Path(repo).resolve(), mode == 'allow')
    print(json.dumps(dict(case=case, mode=mode, passed=passed), sort_keys=True))
    raise SystemExit(int(not passed))
