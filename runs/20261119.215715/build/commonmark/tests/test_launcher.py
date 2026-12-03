"""The root `commonmark` launcher: stdin in, HTML out, exit status 0."""

import os
import subprocess
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
LAUNCHER = APP_ROOT / "commonmark"


def run_launcher(data: bytes, cwd: Path = APP_ROOT) -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(LAUNCHER)],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(cwd),
        timeout=30,
        check=False,
    )


def test_launcher_is_executable():
    assert os.access(LAUNCHER, os.X_OK)


def test_launcher_empty_stdin_gives_empty_stdout_and_status_zero():
    result = run_launcher(b"")
    assert result.returncode == 0
    assert result.stdout == b""


def test_launcher_accepts_utf8_input_and_exits_zero():
    result = run_launcher("héllo\n".encode("utf-8"))
    assert result.returncode == 0
    assert result.stdout.decode("utf-8") == "<p>héllo</p>\n"


def test_launcher_invalid_utf8_still_exits_zero():
    result = run_launcher(b"\xff\xfe broken \x80")
    assert result.returncode == 0


def test_launcher_nul_byte_input_exits_zero():
    result = run_launcher(b"a\x00b")
    assert result.returncode == 0


def test_launcher_runs_from_a_different_working_directory(tmp_path):
    result = run_launcher(b"", cwd=tmp_path)
    assert result.returncode == 0
    assert result.stdout == b""
