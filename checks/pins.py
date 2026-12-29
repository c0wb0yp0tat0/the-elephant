"""Verify component inventories against the exact checkout and committed blobs."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import unicodedata


def git(*args):
    return subprocess.check_output(['git', *args])


def read_sheets(root=Path('.'), refresh=False):
    paths = sorted((root/'checks/pins').glob('*.sha256'))
    seen, sheets, pending = set(), {}, {}

    def register(name):
        key = unicodedata.normalize('NFC', name.casefold())
        if key in seen:
            raise ValueError(f'duplicate or ambiguous path: {name}')
        seen.add(key)

    if not paths:
        raise ValueError('missing checksum sheets')
    for path in paths:
        rel = path.relative_to(root).as_posix()
        register(rel)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'invalid sheet: {path}')
        rows = sheets[rel] = {}
        lines = path.read_text(encoding='utf-8').splitlines()
        active, indices = True, {}
        for i, line in enumerate(lines):
            # Each child adds a new sheet; no child edits its parent's inventory.
            if path.name == 'base.sha256' and line.startswith('# '):
                owner = line[2:]
                if not owner.isidentifier() or owner == 'base':
                    raise ValueError(f'invalid owner: {owner}')
                active = path.with_name(owner + '.sha256') not in paths
                continue
            digest, name = line.split('  ', 1)
            if (not name or Path(name).as_posix() != name or '..' in Path(name).parts
                    or Path(name).is_absolute() or '\\' in name or ':' in name):
                raise ValueError(f'invalid pin path: {name}')
            if active:
                register(name)
                rows[name] = digest
                indices[i] = name
        if not rows and not (lines and path.name == 'base.sha256'):
            raise ValueError(f'empty sheet: {path}')
        if refresh:
            pending[path] = lines, indices
    for lines, indices in pending.values():
        for i, name in indices.items():
            lines[i] = sha256((root/name).read_bytes()).hexdigest() + '  ' + name
    for path, (lines, _) in pending.items():
        data = ('\n'.join(lines) + '\n').encode()
        if path.read_bytes() != data:
            path.write_bytes(data)
    return sheets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', help='refresh listed paths only')
    refresh = parser.parse_args().refresh
    sheets = read_sheets(refresh=refresh)
    files = {name: digest for sheet in sheets.values() for name, digest in sheet.items()}
    if not refresh:
        tree = set(git('ls-tree', '-rz', '--name-only', 'HEAD').decode().split('\0')[:-1])
        extra = tree ^ (files.keys() | sheets.keys())
        if extra:
            raise ValueError(f'inventory mismatch: {sorted(extra)}')
        for name in tree:
            blob = git('cat-file', 'blob', 'HEAD:' + name)
            if Path(name).is_symlink() or Path(name).read_bytes() != blob:
                raise ValueError(f'checkout differs from HEAD: {name}')
            if name in files and sha256(blob).hexdigest() != files[name]:
                raise ValueError(f'pin drift: {name}')
    print(f'{len(files)} pins in {len(sheets)} sheets')


if __name__ == '__main__':
    main()
