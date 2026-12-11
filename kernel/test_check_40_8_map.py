import shutil
import subprocess
import sys
from pathlib import Path


def test_detector_checks_unslugged_mechanism_group(tmp_path):
    source = Path(__file__).parent
    for name in ("check-40-8-map.py", "map_40_8.py"):
        shutil.copy(source / name, tmp_path / name)

    def run():
        return subprocess.run([sys.executable, str(tmp_path / "check-40-8-map.py")], capture_output=True, text=True)

    assert run().returncode == 0
    mapping = tmp_path / "map_40_8.py"
    original = mapping.read_text(encoding="utf-8")
    old = "'Value of Information (VOI/EVPI/EVSI)': 'spine'"
    assert old in original
    mapping.write_text(original.replace(old, "'Value of Information (VOI/EVPI/EVSI)': 'verification'"), encoding="utf-8")
    mutant = run()
    assert mutant.returncode != 0
    assert "distribution" in mutant.stdout
