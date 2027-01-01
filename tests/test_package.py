"""Tests for the installed png2svg package."""

import subprocess
import sys


def test_package_is_importable():
    """Verify that Python can import the installed package."""
    subprocess.run(
        [sys.executable, "-I", "-c", "import png2svg"],
        check=True,
    )
