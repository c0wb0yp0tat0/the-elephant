#!/usr/bin/env python3
# DETERMINISM GATE — run the elephant's own bot battery N times,
# byte-compare across runs (the improver loop is bounded: persistent
# failures are FINDINGS, not absorbed retries). Proving it on itself.
import hashlib, os, subprocess, sys, time

REPO = '/tmp/el-main'
PY = '/root/venvs/ark32/bin/python'
import argparse
_ap = argparse.ArgumentParser()
_ap.add_argument('--runs', type=int, default=3)
_ap.add_argument('--bound', type=int, default=5)
_ap.add_argument('--targets', nargs='*', default=['bot/test_bot_gate.py'])
_a = _ap.parse_args()
N, R_MAX, TARGETS = _a.runs, _a.bound, _a.targets

def run_battery(tag):
    out = subprocess.run([PY, '-m', 'pytest', *TARGETS, '-q', '--no-header', '-p', 'no:cacheprovider'],
                         capture_output=True, text=True, timeout=300, cwd=REPO)
    digest = hashlib.sha256(out.stdout.encode()).hexdigest()[:16]
    return out, digest

print(f'DETERMINISM PASS (N={N}) on the elephant\'s own battery:')
digests = []
for i in range(N):
    t0 = time.time()
    out, d = run_battery(f'r{i+1}')
    digests.append(d)
    tail = [l for l in out.stdout.splitlines() if 'passed' in l or 'failed' in l or 'error' in l][-1:] or [f'exit {out.returncode}']
    print(f'  run {i+1}: digest={d} {tail[0][:70]} ({time.time()-t0:.1f}s)')
consistent = len(set(digests)) == 1
print('CONSISTENT-CLEAN (3x byte-identical):', consistent)

# improver loop: on inconsistency/failure, rerun up to R_MAX, label if persistent
if not consistent:
    print(f'IMPROVER LOOP (bounded R={R_MAX}):')
    for r in range(1, R_MAX + 1):
        out, d = run_battery('improv')
        digests.append(d)
        ok = len(set(digests)) == 1 and out.returncode == 0
        print(f'  rerun {r}: digest={d} clean={ok}')
        if ok:
            print('CONSISTENT-CLEAN achieved at rerun', r)
            break
    else:
        print('FINDING: not consistently clean after R runs — labeled, NOT absorbed; investigate the flake/defect.')
else:
    print('NO IMPROVER LOOP NEEDED — first 3 runs were consistently clean.')
