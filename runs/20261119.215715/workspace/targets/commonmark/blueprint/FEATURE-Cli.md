---
drydock_blueprint_id: 734f2eec-2c11-4b91-9a18-e5f2e53327f5
drydock_core_id: 734f2eec-2c11-4b91-9a18-e5f2e53327f5
---
# FEATURE: Command-Line Interface

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | The `commonmark` executable reads UTF-8 Markdown on stdin, writes HTML on stdout, and normalizes input per the spec. |

## Purpose

Provide the single deliverable executable `commonmark` at the application root, plus input
normalization (`U+0000` replacement and line-ending splitting) and a concise README.

## Interface

- Invocation: `./commonmark` with no arguments; input on stdin, HTML on stdout.
- The launcher is a POSIX shell script that resolves its own directory (it is run from arbitrary working directories), activates `.venv` when present, and executes `python3 -m commonmark_core`.
- `__main__.main` reads all of stdin as bytes, decodes UTF-8 with undecodable bytes replaced by U+FFFD, runs `markdown_to_html`, and writes UTF-8 bytes to stdout.
- Exit status 0 on success, including for empty input, which yields empty output.
- Stderr stays empty on success.

## Preprocess API (`commonmark_core.preprocess`)

- `normalize_input(text: str) -> str`: replaces every U+0000 with U+FFFD and changes nothing else.
- `split_lines(text: str) -> list[str]`: splits on LF, CR not followed by LF, or CRLF. Line endings are not included in the returned lines. A final line ending does not produce an extra empty line; empty text yields an empty list.

## README

`README.md` concisely describes the stdin/stdout interface: run `./commonmark < input.md > output.html`, UTF-8 in and out, exit status 0 on success, CommonMark 0.31.2.

## Decisions

- Undecodable input bytes are replaced rather than rejected so that exit status stays 0.
- Soft line breaks render as newlines (see ARCHITECTURE.md).

## Programmatic Acceptance

=== AC cli-nul-replacement ===
Intent: Every U+0000 in the input becomes U+FFFD and no other character changes.
Requires: executable=python3; scope=test

import os
import sys

sys.path.insert(0, os.getcwd())
from commonmark_core.preprocess import normalize_input

nul = chr(0)
repl = chr(0xFFFD)
source = "a" + nul + "b" + nul + nul + "c"
result = normalize_input(source)
assert result == source.replace(nul, repl)
assert nul not in result
assert len(result) == len(source)
=== END AC cli-nul-replacement ===

=== AC cli-line-endings ===
Intent: LF, CR, and CRLF each end a line, and the lines come back without their endings.
Requires: executable=python3; scope=test

import os
import sys

sys.path.insert(0, os.getcwd())
from commonmark_core.preprocess import split_lines

parts = ["one", "two", "three", "four"]
source = parts[0] + "\r\n" + parts[1] + "\r" + parts[2] + "\n" + parts[3]
assert split_lines(source) == parts

# a final line ending adds no extra empty line
assert split_lines("\n".join(parts) + "\n") == parts
assert split_lines("") == []
=== END AC cli-line-endings ===

=== AC cli-empty-input ===
Intent: Empty standard input produces empty standard output and exit status 0.
Requires: executable=python3; scope=test

import os
import subprocess
import sys

payload = b""
result = subprocess.run([os.path.abspath("commonmark")], input=payload, capture_output=True)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
assert result.stdout == payload
=== END AC cli-empty-input ===

=== AC cli-utf8-input-exit-zero ===
Intent: Valid UTF-8 input including a non-ASCII character is accepted and yields UTF-8 output with exit status 0.
Requires: executable=python3; scope=test

import os
import subprocess
import sys

source = "caf" + chr(0xE9) + "\n"
result = subprocess.run(
    [os.path.abspath("commonmark")], input=source.encode("utf-8"), capture_output=True
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
result.stdout.decode("utf-8")
=== END AC cli-utf8-input-exit-zero ===

=== AC cli-nul-input-exit-zero ===
Intent: Input containing a NUL byte is processed successfully with exit status 0.
Requires: executable=python3; scope=test

import os
import subprocess
import sys

payload = b"a" + bytes([0]) + b"b\n"
result = subprocess.run([os.path.abspath("commonmark")], input=payload, capture_output=True)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
result.stdout.decode("utf-8")
=== END AC cli-nul-input-exit-zero ===

## User Acceptance

- None.

## Guardrails

- Do not modify any file under `sources/`.
- The executable is named `commonmark` and lives at the application root.
- No public Markdown implementation may be used.
- Input is UTF-8; U+0000 becomes U+FFFD.
