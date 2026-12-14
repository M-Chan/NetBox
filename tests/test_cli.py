import subprocess
import sys

from netbox import __version__


def test_cli_version():
    cmd = [sys.executable, "-m", "netbox", "--version"]
    assert subprocess.check_output(cmd).decode().strip() == __version__
