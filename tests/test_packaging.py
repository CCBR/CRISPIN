"""Regression tests for the installed CRISPIN package."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
from crispin import src


def test_installed_launcher_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    """Run the bundled launcher, which executes the installed main.py directly."""
    installed_root = Path(src.__file__).resolve().parents[1]
    monkeypatch.setenv("PATH", str(Path(sys.executable).parent), prepend=os.pathsep)

    result = subprocess.run(
        [installed_root / "bin" / "crispin", "--version"],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
    )
    assert "crispin, version" in result.stdout
