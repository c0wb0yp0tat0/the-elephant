"""F-330: the ARK version guard accepts 3.3.0 (PyPI latest; validate_bytes passes 5/5 with the 3.2.0 digests)."""
import json
from pathlib import Path
import sys


def observe(root, normal):
    root = Path(root)
    ark = root / 'kernel' / 'ark.py'
    interop = root / 'checks' / 'test_ark_interop.py'
    if not ark.is_file() or not interop.is_file():
        return False
    return ("('3.1.0', '3.2.0', '3.3.0')" in ark.read_text(encoding='utf-8')
            and 'test_330_accepted' in interop.read_text(encoding='utf-8'))


if __name__ == '__main__':
    root, case, mode = sys.argv[1:]
    passed = observe(Path(root), mode == 'allow')
    print(json.dumps({'case': case, 'mode': mode, 'passed': passed}, sort_keys=True))
    raise SystemExit(0 if passed else 1)
