"""Measure reads, not wall time. A later revocation must still take effect."""
import json
from pathlib import Path
import sys
import tempfile

root, case, mode = sys.argv[1:]
sys.path.insert(0, str(Path(root) / 'proto'))
from fams.authority import Tombstones
from fams.derived import DerivedRegistry
from fams.flywheel import FlywheelEngine
from fams.index import FailureIndex


class Meter(Tombstones):
    reads = queries = 0

    def rows(self):
        self.reads += 1
        return super().rows()

    def ancestors_in(self, db, ref):
        self.queries += 1
        return super().ancestors_in(db, ref)


def observe(folder):
    class Legacy(Tombstones):
        def revoked_in(self, db, ref):
            return super().revoked_in(db, ref)

    legacy = DerivedRegistry(Legacy(folder / 'legacy'))
    legacy.register('item', 'summary', 'source')
    assert not legacy.rows()[0]['revoked']
    store = Meter(folder / 'history')
    reg = DerivedRegistry(store)
    engine = FlywheelEngine(FailureIndex(), store, derived=reg)
    for i in range(8):
        reg.register(str(i + 1), 'summary', str(i))
        engine.index.add('parse', 'fix', 'owner', str(i))
    store.reads = store.queries = 0
    assert engine.guard.check('absent', '8').action == 'allow'
    single_walk = store.queries == 1
    store.revoke('0', 'invalid', 'test')
    store.reads = 0
    assert engine.guard.check('parse').action == 'allow'
    one_scan = store.reads == 1
    assert engine.check('parse', '8').action == 'block'
    store.queries = 0
    assert not reg.rows_for('absent')
    return mode == 'allow' or (one_scan and single_walk and store.queries == 0)


with tempfile.TemporaryDirectory() as folder:
    passed = observe(Path(folder))
print(json.dumps(dict(case=case, mode=mode, passed=passed), sort_keys=True))
raise SystemExit(int(not passed))
