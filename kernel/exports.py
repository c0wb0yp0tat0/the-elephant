"""Verify delivered ARK bytes. Run: python kernel/exports.py LEDGER.

--build-edition reproduces the immutable historical edition in a fresh directory;
normal verification never writes. The original observations stay at their paths.
"""
from __future__ import annotations

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path, PureWindowsPath
import subprocess
import tempfile

SOURCE = 'b34eed2717e17fbf51e87968af1ac65c4b917c0e'
EDITION = Path('archive/ark-3.1.0-edition-1')
GRAPH, DECISIONS = '-ceg.json', '-decisions.json'
CORE = ('protocol', 'claims', 'evidence_anchors', 'support_edges', 'claim_relations', 'uncertainties')


def ark_api():
    if version('academic-research-kernel') != '3.1.0':
        raise ValueError('validation requires academic-research-kernel==3.1.0')
    from academic_research_kernel import state_db
    return state_db


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def graph_errors(doc):
    ark = ark_api()
    errors = list(ark.validate_schema(doc, 'claim-evidence-graph.schema.json'))
    if not errors:
        facts = ark.validate_ceg_semantics(doc)
        errors.extend(facts['semantic_errors'])
        if facts['dangling_edges']:
            errors.append('dangling evidence edges')
    return errors


def validate_bytes(graph, decisions):
    doc, ledger = json.loads(graph), json.loads(decisions)
    errors = graph_errors(doc) + list(ark_api().validate_decision_ledger_semantics(ledger))
    if errors:
        raise ValueError('; '.join(map(str, errors)))
    return {'graph_sha256': sha(graph), 'decisions_sha256': sha(decisions),
            'decision_count': len(ledger['decisions']), 'event_count': len(ledger['state_events'])}


def validate_pair(graph, decisions):
    return validate_bytes(graph.read_bytes(), decisions.read_bytes())


def local_locator(loc):
    return loc.startswith(('/', '<workspace>/', '~/', '\\')) or bool(PureWindowsPath(loc).drive)


def check_public(doc):
    if isinstance(doc, dict):
        if isinstance(doc.get('locator'), str) and local_locator(doc['locator']):
            raise ValueError('machine-local locator in public export')
        for value in doc.values():
            check_public(value)
    elif isinstance(doc, list):
        for value in doc:
            check_public(value)


def bundle_name(prefix, bindings):
    return prefix + '-' + sha((bindings['graph_sha256'] + bindings['decisions_sha256']).encode())


def publish_pair(run, directory, prefix):
    """Rename a fully validated directory once. Never replace an earlier edition."""
    directory.mkdir(parents=True, exist_ok=True)
    # Keep staging outside the receipts tree copied by the ledger sync.
    with tempfile.TemporaryDirectory(dir=directory.parent, prefix='.ark-') as tmp:
        bundle = Path(tmp) / 'bundle'
        bundle.mkdir()
        graph, decisions = (bundle / (prefix + suffix) for suffix in (GRAPH, DECISIONS))
        run('--action', 'export-ceg', '--output', str(graph))
        run('--action', 'export-decisions', '--output', str(decisions))
        # DB checks bind references to registered artifacts; the independent
        # byte checks below catch failures introduced during export/transport.
        for action, suffix in (('validate-ceg', '-validation.json'),
                               ('validate-decisions', '-decisions-validation.json')):
            report = bundle / (prefix + suffix)
            raw_report = run('--action', action)
            report.write_text(raw_report, encoding='utf-8')
            if json.loads(raw_report).get('valid') is not True:
                raise ValueError(f'{action}: authoritative database failed validation')
        bindings = validate_pair(graph, decisions)
        for p in (graph, decisions):
            check_public(json.loads(p.read_bytes()))
        name = bundle_name(prefix, bindings)
        target = directory / name
        try:
            if not target.exists():
                bundle.rename(target)
                return dict(bindings, directory=name)
        except OSError:
            if not target.is_dir():  # A concurrent publisher may have won the rename.
                raise
        if (target.is_symlink() or not target.is_dir() or
                {p.name for p in target.iterdir()} != {p.name for p in bundle.iterdir()} or
                any(not (target / p.name).is_file() or (target / p.name).is_symlink() or
                    (target / p.name).read_bytes() != p.read_bytes() for p in bundle.iterdir())):
            raise ValueError(f'existing bundle differs from validated export: {target}')
        return dict(bindings, directory=name)


def pairs(names):
    graphs = {s[:-len(GRAPH)] for s in names if s.endswith(GRAPH)}
    decisions = {s[:-len(DECISIONS)] for s in names if s.endswith(DECISIONS)}
    if not graphs or graphs != decisions:
        raise ValueError(f'empty export set or unpaired exports: {sorted(graphs ^ decisions)}')
    return sorted(graphs)


def corrected(raw):
    """Only repair observed anchor paths; prove the known redaction explains the digest."""
    ark = ark_api()
    doc = json.loads(raw)
    errors = graph_errors(doc)
    if errors:
        if (len(errors) != 1 or not errors[0].startswith('graph_digest mismatch') or
                graph_errors(json.loads(raw.replace(b'<workspace>/', b'/root/workspace/')))):
            raise ValueError(f'unexplained source failure: {errors}')
    changes = []
    for anchor in doc['evidence_anchors']:
        loc = anchor.get('locator', '')
        if not local_locator(loc):
            continue
        roots = ('<workspace>/repos/the-elephant/', '/home/runner/work/the-elephant/the-elephant/')
        prefix = next((p for p in roots if loc.startswith(p)), None)
        if prefix:
            new = loc.removeprefix(prefix)
        elif loc == '/tmp/bw-card-out/latest.json':
            # Hash of the old locator string, NOT a hash of missing file contents.
            new = 'urn:elephant:locator-sha256:' + sha(loc.encode())
        else:
            raise ValueError(f'unrecognized historical locator {loc!r}')
        changes.append({'anchor': anchor['id'], 'old_sha256': sha(loc.encode()), 'new': new})
        anchor['locator'] = new
    if changes:
        doc['graph_digest'] = ark.sha256_hex(ark.canonical_json({k: doc[k] for k in CORE}))
        doc['graph_id'] = 'ceg-' + doc['graph_digest'][:16]
    check_public(doc)
    result = (json.dumps(doc, indent=2, ensure_ascii=False) + '\n').encode() if changes else raw
    return result, errors, changes


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])


def source_tree(root, commit):
    tree = {}
    for entry in git(root, 'ls-tree', '-rz', commit).split(b'\0'):
        if entry:
            meta, path = entry.split(b'\t', 1)
            tree[path.decode()] = meta.split()[-1].decode()
    return tree


def audit_originals(root, commit):
    tree = source_tree(root, commit)
    count = failures = 0
    for key in pairs(tree):
        raw, ledger = (git(root, 'cat-file', 'blob', tree[key + s]) for s in (GRAPH, DECISIONS))
        errors = graph_errors(json.loads(raw)) + list(ark_api().validate_decision_ledger_semantics(json.loads(ledger)))
        if errors:
            print(key, *errors, sep=': ')
        failures += bool(errors)
        count += 1
    print(f'{commit}: {count} original pairs, {failures} failed')
    return int(bool(failures))


def source_edition(root, dest, build):
    tree = source_tree(root, SOURCE)
    records = []
    entries = pairs(tree)
    for key in entries:
        g, d = key + GRAPH, key + DECISIONS
        raw, ledger = (git(root, 'cat-file', 'blob', tree[p]) for p in (g, d))
        if any((root / p).read_bytes() != data for p, data in ((g, raw), (d, ledger))):
            raise ValueError(f'historical observation changed: {key}')
        fixed, errors, changes = corrected(raw)
        for change in changes:
            locator = change['new']
            if not locator.startswith('urn:') and locator not in tree:
                raise ValueError(f'unresolved historical locator: {locator}')
        check_public(json.loads(ledger))
        bindings = validate_bytes(fixed, ledger)
        for name, data in ((g, fixed), (d, ledger)):
            path = dest / name
            if build:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            if path.read_bytes() != data:
                raise ValueError(f'edition does not reproduce: {name}')
        records.append(dict(prefix=key, source_graph_blob=tree[g], source_decisions_blob=tree[d],
                            source_graph_sha256=sha(raw), source_decisions_sha256=sha(ledger),
                            source_graph_errors=errors, anchor_changes=changes, **bindings))
    manifest = {'source_commit': SOURCE, 'ark_version': '3.1.0', 'pairs': records}
    path = dest / 'supersessions.json'
    if build:
        path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    if json.loads(path.read_bytes()) != manifest or pairs(file_names(dest)) != entries:
        raise ValueError('edition inventory mismatch')
    return entries, sum(bool(row['source_graph_errors']) for row in records)


def file_names(root):
    return [p.relative_to(root).as_posix() for suffix in (GRAPH, DECISIONS) for p in root.rglob('*' + suffix)]


def check_cards(receipts, bundles):
    prefixes = {directory.rsplit('-', 1)[0] for directory in bundles}
    for path in receipts.glob('*-card.json'):
        card = json.loads(path.read_bytes())
        kernel = card.get('kernel', {})
        prefix = path.name.removesuffix('-card.json')
        if prefix in ('latest', 'latest-batch'):
            prefix = 'digest-' + card.get('digest_sha256', '')[:12]
        if (prefix not in prefixes and
                not any(key in kernel for key in ('directory', 'graph_sha256', 'decisions_sha256'))):
            continue  # Historical flat cards predate bundle bindings.
        directory = kernel.get('directory')
        expected = bundles.get(directory)
        if (expected is None or directory != bundle_name(prefix, expected) or
                any(kernel.get(k) != v for k, v in expected.items())):
            raise ValueError(f'{path}: card binding does not match delivered bundle')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--build-edition', action='store_true')
    mode.add_argument('--audit-originals', metavar='COMMIT', help='audit original Git blobs; nonzero if any fail')
    args = parser.parse_args()
    root = args.directory.resolve(strict=True)
    if args.audit_originals:
        return audit_originals(root, args.audit_originals)
    edition = root / EDITION
    if args.build_edition:
        if edition.exists():
            raise ValueError('refusing to replace existing edition')
        edition.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=edition.parent) as tmp:
            stage = Path(tmp) / 'edition'
            source_edition(root, stage, True)
            stage.rename(edition)
    names = file_names(root)
    expected = set()
    if edition.exists() or (root / '.git').exists():
        originals, bad = source_edition(root, edition, False)
        expected = set(originals)
        print(f'originals: {len(originals)} pairs, {bad} graph digest mismatches; all decision ledgers valid')
    active = [k for k in pairs(names) if k not in expected]
    receipts = root / 'bot/receipts'
    bundles = {}
    for k in active:
        try:
            g, d = root / (k + GRAPH), root / (k + DECISIONS)
            bindings = validate_pair(g, d)
            bundle = g.parent
            if bundle.parent == receipts:
                if bundle.name != bundle_name(Path(k).name, bindings):
                    raise ValueError('bundle directory does not match delivered bytes')
                bundles[bundle.name] = bindings
            for p in (g, d):
                check_public(json.loads(p.read_bytes()))
        except ValueError as exc:
            raise ValueError(f'{k}: {exc}') from exc
    check_cards(receipts, bundles)
    print(f'validated final bytes for {len(active)} CEG/decision pairs')


if __name__ == '__main__':
    raise SystemExit(main())
