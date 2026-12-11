#!/bin/sh
set -eu
[ "$#" -eq 0 ] || { echo "usage: kernel/run.sh" >&2; exit 2; }
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 - "$ROOT" <<'PY'
import datetime
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
manifest = root / "kernel" / "engine-manifest.txt"
self_files = {"kernel/engine-manifest.txt", "kernel/receipts.json"}
files = sorted(line.strip() for line in manifest.read_text(encoding="utf-8").splitlines()
               if line.strip() and not line.startswith("#") and line.strip() not in self_files)
receipts = {
    "algorithm": "sha256",
    "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "files": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in files},
}
(root / "kernel" / "receipts.json").write_text(json.dumps(receipts, indent=2) + "\n", encoding="utf-8")
print("RECEIPTS WRITTEN", len(receipts["files"]))
PY
