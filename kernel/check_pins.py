"""Check tracked engine inventory, Git blobs and bytes visible to the runtime."""
import hashlib
import json
from pathlib import Path
import subprocess
import unicodedata


def unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("duplicate JSON key in receipt")
    return result


def verify():
    def git(*args):
        return subprocess.check_output(["git", *args])

    manifest = "kernel/engine-manifest.txt"
    receipts = "kernel/receipts.json"
    tree = git("ls-tree", "-rz", "--name-only", "HEAD").decode().split("\0")[:-1]
    names = set()
    for name in tree:
        key = unicodedata.normalize("NFC", name.casefold())
        if key in names:
            raise ValueError(f"ambiguous checkout name: {name}")
        names.add(key)
    for name in (manifest, receipts):
        if Path(name).read_bytes() != git("show", "HEAD:" + name):
            raise ValueError(f"metadata differs from HEAD: {name}")
    listed = [s.strip() for s in Path(manifest).read_text(encoding="utf-8").splitlines()
              if s.strip() and not s.lstrip().startswith("#")]
    if sorted(tree) != sorted(listed):
        raise ValueError(f"manifest mismatch or duplicate: {sorted(set(tree) ^ set(listed))}")
    data = json.loads(Path(receipts).read_bytes(), object_pairs_hook=unique)
    pins = data["files"]
    if data["algorithm"] != "sha256" or set(pins) != set(tree) - {manifest, receipts}:
        raise ValueError("expected one SHA-256 per engine file")
    for name, expected in pins.items():
        blob = git("cat-file", "blob", "HEAD:" + name)
        if hashlib.sha256(blob).hexdigest() != expected or Path(name).read_bytes() != blob:
            raise ValueError(f"blob, pin or checkout mismatch: {name}")
    print(f"Verified {len(pins)} blobs and checkout files, {len(tree)} tracked paths")


if __name__ == "__main__":
    verify()
