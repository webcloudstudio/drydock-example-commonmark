---
drydock_blueprint_id: 597aa91e-7424-4846-bb80-0d2faa2f1ae0
drydock_core_id: 597aa91e-7424-4846-bb80-0d2faa2f1ae0
---
# FEATURE: Code Spans

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Inline code spans delimited by equal-length backtick strings, with the spec's content normalization. |

## Purpose

Register a handler for the backtick trigger in the inline scanner so that code spans are
recognized per the CommonMark 0.31.2 "Code spans" section.

## Status

Planned. Phase 2.

## Trigger

The inline scanner meets a backtick character.

## Sequence

1. Read the full backtick string at the current position (a maximal run of backticks).
2. Scan forward for the next backtick string of exactly equal length. Longer or shorter strings
   do not close the span.
3. If found, the content between them is normalized: line endings become spaces; then if the
   content both begins and ends with a space character and is not entirely spaces, one space is
   removed from each end. Only the space character counts, not other Unicode whitespace.
4. The node renders as `<code>` with HTML-escaped content. Interior spaces are not collapsed.
   Backslash escapes and entity references are not processed inside the span.
5. If no matching closer exists, the whole opening backtick string is emitted as literal text and
   scanning resumes after it.
6. Because the scanner is left to right, a code span has the same precedence as autolinks and raw
   HTML: whichever construct starts leftmost wins. Code spans bind more tightly than emphasis and
   link brackets.

## Interface

- Handler registered for the backtick character via `register_handler`.
- Node kind `code` with a literal string.

## Routes

- None.

## Reads

- Subject text of the current leaf block.

## Writes

- A `code` inline node.

## Programmatic Acceptance

=== AC cs-ex330 ===
Intent: A simple code span renders as code (spec example 330).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5908-5912

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "330"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex330 ===

=== AC cs-ex331 ===
Intent: Double-backtick delimiters allow a literal backtick, and one space is stripped from each side (spec example 331).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5919-5923

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "331"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex331 ===

=== AC cs-ex332 ===
Intent: Stripping the surrounding spaces lets a span contain only backticks (spec example 332).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5929-5933

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "332"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex332 ===

=== AC cs-ex333 ===
Intent: Only one space is stripped from each side of a code span (spec example 333).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5937-5941

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "333"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex333 ===

=== AC cs-ex334 ===
Intent: Stripping only happens when a space is on both sides (spec example 334).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5946-5950

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "334"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex334 ===

=== AC cs-ex335 ===
Intent: Only the space character is stripped, not other Unicode whitespace (spec example 335).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5955-5959

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "335"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex335 ===

=== AC cs-ex336 ===
Intent: A code span made entirely of spaces is not stripped (spec example 336).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5963-5969

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "336"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex336 ===

=== AC cs-ex337 ===
Intent: Line endings inside a code span are treated as spaces (spec example 337).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5974-5982

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "337"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex337 ===

=== AC cs-ex338 ===
Intent: A trailing space before the closing line is kept when only one side has a space (spec example 338).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5984-5990

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "338"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex338 ===

=== AC cs-ex339 ===
Intent: Interior spaces in a code span are not collapsed (spec example 339).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:5995-6000

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "339"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex339 ===

=== AC cs-ex340 ===
Intent: Backslashes are literal inside a code span, so a backslash before a backtick does not escape it (spec example 340).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6012-6016

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "340"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex340 ===

=== AC cs-ex341 ===
Intent: A longer delimiter lets the content contain a shorter backtick string (spec example 341).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6023-6027

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "341"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex341 ===

=== AC cs-ex342 ===
Intent: A single-backtick span may contain a double-backtick string (spec example 342).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6029-6033

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "342"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex342 ===

=== AC cs-ex343 ===
Intent: Code span backticks take precedence over an emphasis marker inside the span (spec example 343).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6041-6045

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "343"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex343 ===

=== AC cs-ex344 ===
Intent: A code span swallows what would otherwise be link text brackets and destination (spec example 344).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6050-6054

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "344"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex344 ===

=== AC cs-ex349 ===
Intent: An opening backtick string with no equal-length closer is literal text (spec example 349).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6097-6101

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "349"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex349 ===

=== AC cs-ex350 ===
Intent: A lone backtick with no closer stays literal (spec example 350).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6104-6108

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "350"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex350 ===

=== AC cs-ex351 ===
Intent: Opening and closing backtick strings must be equal in length, so a single backtick stays literal before a double-backtick span (spec example 351).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6113-6117

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Code spans", "--number", "351"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC cs-ex351 ===

## User Acceptance

- None.

## Guardrails

- Never use a public Markdown implementation.
- Backslash escapes and entity references are never processed inside a code span.
- Do not special-case spec examples or edit the supplied runner assets under `sources/`.
- Do not require raw HTML or autolink capabilities in this story; cross-feature examples 345 to 348 are gated by the later integration story.
