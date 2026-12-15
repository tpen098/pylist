import subprocess


def test_cli_starts() -> None:
    subprocess.run("pylist", check=True, stdin=subprocess.DEVNULL, timeout=10)
