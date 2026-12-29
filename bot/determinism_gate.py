#!/usr/bin/env python3
# DETERMINISM GATE v2 — run the forensic battery N times; verdict =
# (a) byte-identical NORMALIZED output across runs (durations/timings
# stripped: they are volatile by design), and (b) no UNEXPECTED failures
# (a pre-registered known-failures allowlist blocks only what it names).
import argparse, hashlib, os, re, subprocess, sys, time

REPO = os.getcwd()  # resolved from the invocation - never a hardcoded rig path (a hardcode is the class we hunt)
PY = sys.executable  # the runner's python, never a rig path
_ap = argparse.ArgumentParser()
_ap.add_argument('--runs', type=int, default=3)
_ap.add_argument('--bound', type=int, default=5)
_ap.add_argument('--targets', nargs='*', default=['bot/test_bot_gate.py'])
_ap.add_argument('--known-failures', nargs='*', default=[])
_ap.add_argument('--known-failures-file', default=None)
_a = _ap.parse_args()
N, R_MAX, TARGETS, KNOWN = _a.runs, _a.bound, _a.targets, set(_a.known_failures)
if _a.known_failures_file:
    KNOWN = set(l.rstrip(chr(13)).strip() for l in open(_a.known_failures_file) if l.strip())
print('ALLOWLIST BOUND:', len(KNOWN), 'entries (from file' if _a.known_failures_file else 'entries (argv)')

TIMING = re.compile(r'\bin \d+\.\d{1,3}s\b')
TMPID = re.compile(r'pytest-\d+')
ADDR = re.compile(r'0x[0-9a-fA-F]+')
def normalize(s):
    s = TIMING.sub('in T', s)
    s = TMPID.sub('pytest-N', s)
    s = ADDR.sub('0xX', s)
    return '\n'.join(l for l in s.splitlines() if l.strip())

def run_battery():
    out = subprocess.run([PY, '-m', 'pytest', *TARGETS, '-q', '--no-header', '-p', 'no:cacheprovider', '-rf'],
                         capture_output=True, text=True, timeout=300, cwd=REPO)
    fails = re.findall(r'^FAILED (\S+)', out.stdout, re.M)
    unexpected = sorted(set(f.split('::', 1)[-1] for f in fails) - KNOWN)
    digest = hashlib.sha256(normalize(out.stdout).encode()).hexdigest()[:16]
    return digest, set(fails), unexpected, out.returncode, fails

print(f'DETERMINISM GATE v2 (N={N}, bound={R_MAX}):')
digests, fail_sets, unexp = [], [], []
for i in range(N):
    t0 = time.time()
    d, fs, u, rc, fails = run_battery()
    digests.append(d); fail_sets.append(fs); unexp.append(u)
    print(f'  run {i+1}: digest={d} fails={len(fs)} unexpected={len(u)} ({time.time()-t0:.1f}s)')

deterministic = len(set(digests)) == 1
unexpected_any = set().union(*unexp) if unexp else set()
print('DETERMINISTIC (normalized, N runs):', deterministic)
print('UNEXPECTED FAILURES:', sorted(unexpected_any) if unexpected_any else 'NONE')
consistent_clean = deterministic and not unexpected_any
print('CONSISTENT-CLEAN:', consistent_clean)
if not consistent_clean:
    print(f'IMPROVER LOOP (bounded R={R_MAX}):')
    for r in range(1, R_MAX + 1):
        d, fs, u, rc, fails = run_battery()
        digests.append(d); unexpected_any |= set(u)
        det = len(set(digests)) == 1
        ok = det and not unexpected_any
        print(f'  rerun {r}: digest={d} unexpected={len(unexpected_any)} clean={ok}')
        if ok:
            print('CONSISTENT-CLEAN achieved at rerun', r); consistent_clean = True; break
    if not consistent_clean:
        print('FINDING: not consistently clean after R runs - labeled, NOT absorbed.')
observed = set().union(*fail_sets) if fail_sets else set()
stale = sorted(KNOWN - observed)
if stale:
    print('STALE-ALLOWLIST: these known failures did NOT appear - guard fails:', stale)
    consistent_clean = False
print('KNOWN-FAILURES blocklist used:', sorted(KNOWN) or '(none)')
print('ZERO-UNEXPECTED + DETERMINISTIC = the commit claim is proven' if consistent_clean else 'GATE RED - investigate before any commit rides on it')
if not consistent_clean:
    import sys
    sys.exit(1)
