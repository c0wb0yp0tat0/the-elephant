"""Read one strict-check observation before any ledger write."""
from pathlib import Path
import re
import subprocess
import sys


def strict_count():
    try:
        proc = subprocess.run([sys.executable, str(Path(__file__).with_name('40-8-reply-strict.py'))],
                              capture_output=True, text=True, timeout=120)
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as exc:
        print(f'UNAVAILABLE: {exc}', file=sys.stderr)
        raise SystemExit(3) from exc
    if proc.returncode == 2 and re.search(r'^40/8 composition \(STRICT\) — DENIED:', proc.stdout, re.M):
        print('DENIED: strict checker refused the measurement', file=sys.stderr)
        raise SystemExit(2)
    matches = re.findall(r'^40/8 composition \(STRICT, catalog triggers\) — ([0-9]{1,2})/40 fired$', proc.stdout, re.M)
    if len(matches) == 1:
        count = int(matches[0])
        if count <= 40 and proc.returncode == (0 if count == 40 else 1):
            return count
    print(f'UNAVAILABLE: no valid strict measurement (exit {proc.returncode}): {proc.stderr[:200]}', file=sys.stderr)
    raise SystemExit(3)


if __name__ == '__main__':
    print(strict_count())
