"""Smoke tests for CLI bootstrapping."""

from __future__ import annotations

import subprocess
import sys


def test_main_smoke_runs() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "src.main"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "Hello Template" in result.stdout
