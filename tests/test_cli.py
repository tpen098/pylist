import subprocess
import sys
import sysconfig
from pathlib import Path


def test_cli_starts() -> None:
    scripts = Path(sysconfig.get_path("scripts"))
    cli = scripts / ("pylist.exe" if sys.platform == "win32" else "pylist")
    subprocess.run([cli], check=True, stdin=subprocess.DEVNULL, timeout=10)
