"""Command-line entry points: ``convert`` and ``main`` in ``commonmark_core.__main__``.

Each test acts on the entry point, then reads the result back: the returned bytes, the bytes
written to a replacement stdout buffer, or the returned exit status.
"""

import io
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.__main__ import convert, main

APP_ROOT = Path(__file__).resolve().parent.parent
LAUNCHER = APP_ROOT / "commonmark"
REPLACEMENT = "�"


def run_main_with_stdin(data: bytes) -> tuple[int, bytes]:
    """Run ``main`` with ``data`` as stdin; return (exit status, bytes written to stdout)."""
    stdin = io.TextIOWrapper(io.BytesIO(data), encoding="utf-8")
    stdout_buffer = io.BytesIO()
    stdout = io.TextIOWrapper(stdout_buffer, encoding="utf-8")
    original_stdin, original_stdout = sys.stdin, sys.stdout
    sys.stdin, sys.stdout = stdin, stdout
    try:
        status = main()
    finally:
        sys.stdin, sys.stdout = original_stdin, original_stdout
    stdout.flush()
    return status, stdout_buffer.getvalue()


def run_launcher(data: bytes, args=(), cwd: Path = APP_ROOT) -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(LAUNCHER), *args],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(cwd),
        timeout=30,
        check=False,
    )


# convert(bytes) -> bytes


def test_convert_empty_bytes_gives_empty_bytes():
    assert convert(b"") == b""


def test_convert_returns_utf8_bytes_matching_markdown_to_html():
    text = "café ünïcode\n"
    assert convert(text.encode("utf-8")) == markdown_to_html(text).encode("utf-8")


def test_convert_invalid_utf8_bytes_become_replacement_characters():
    assert convert(b"\xff") == markdown_to_html(REPLACEMENT).encode("utf-8")


def test_convert_truncated_multibyte_sequence_becomes_one_replacement_per_bad_byte():
    # "\xe2\x82" is an incomplete three-byte sequence; decode with errors="replace" gives one
    # replacement for the truncated sequence.
    assert convert(b"a\xe2\x82b") == markdown_to_html("a" + REPLACEMENT + "b").encode("utf-8")


def test_convert_nul_byte_becomes_replacement_character():
    assert convert(b"a\x00b") == markdown_to_html("a" + REPLACEMENT + "b").encode("utf-8")


def test_convert_many_nul_bytes_each_become_replacement_character():
    assert convert(b"\x00" * 50) == markdown_to_html(REPLACEMENT * 50).encode("utf-8")


def test_convert_output_is_decodable_as_utf8():
    result = convert("é\n".encode("utf-8"))
    assert result.decode("utf-8") == markdown_to_html("é\n")


# main() -> int


def test_main_empty_stdin_returns_zero_and_writes_nothing():
    status, out = run_main_with_stdin(b"")
    assert status == 0
    assert out == b""


def test_main_utf8_stdin_returns_zero_and_writes_converted_html():
    text = "héllo\n"
    status, out = run_main_with_stdin(text.encode("utf-8"))
    assert status == 0
    assert out == markdown_to_html(text).encode("utf-8")


def test_main_invalid_utf8_stdin_returns_zero():
    status, _ = run_main_with_stdin(b"\xff\xfe\x80")
    assert status == 0


def test_main_nul_stdin_returns_zero():
    status, _ = run_main_with_stdin(b"a\x00b\n")
    assert status == 0


def test_main_reads_all_of_stdin_before_writing():
    data = b"line one\n" * 1000
    status, out = run_main_with_stdin(data)
    assert status == 0
    assert out == markdown_to_html(data.decode("utf-8")).encode("utf-8")


# launcher `commonmark`


def test_launcher_success_leaves_stderr_empty():
    result = run_launcher("text\n".encode("utf-8"))
    assert result.returncode == 0
    assert result.stderr == b""


def test_launcher_crlf_input_exits_zero_with_utf8_stdout():
    result = run_launcher(b"a\r\nb\r\n")
    assert result.returncode == 0
    assert result.stdout == markdown_to_html("a\nb\n").encode("utf-8")


def test_launcher_stdout_equals_convert_of_stdin():
    data = "# Title\n\ncafé\n".encode("utf-8")
    result = run_launcher(data)
    assert result.returncode == 0
    assert result.stdout == convert(data)


def test_launcher_ignores_extra_arguments_and_still_reads_stdin():
    data = "x\n".encode("utf-8")
    result = run_launcher(data, args=("ignored",))
    assert result.returncode == 0
    assert result.stdout == convert(data)


def test_launcher_works_without_a_virtual_environment(tmp_path):
    # Copy the launcher and package to a directory with no .venv; the launcher must still
    # resolve its own directory and run the package with the system python3.
    app = tmp_path / "app"
    app.mkdir()
    shutil.copy2(LAUNCHER, app / "commonmark")
    shutil.copytree(
        APP_ROOT / "commonmark_core",
        app / "commonmark_core",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    assert not (app / ".venv").exists()
    result = subprocess.run(
        [str(app / "commonmark")],
        input=b"",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(tmp_path),
        timeout=30,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout == b""
    assert result.stderr == b""
