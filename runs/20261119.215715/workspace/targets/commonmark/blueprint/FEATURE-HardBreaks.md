---
drydock_blueprint_id: 4e498a20-c161-45ef-9022-a3c164d49e2a
drydock_core_id: 4e498a20-c161-45ef-9022-a3c164d49e2a
---
# FEATURE: Hard Line Breaks

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Hard line breaks from two trailing spaces or a trailing backslash inside inline content. |
| Phase       | 2 |

## Purpose

Renders hard line breaks as `<br />` followed by a newline, so `./commonmark` distinguishes hard from soft line breaks. Delivers `inline.hard_break`.

## Behavior

- A line ending preceded by two or more spaces, or by a backslash, within inline content becomes `<br />` followed by a newline; spaces at the start of the next line are dropped.
- Not applied inside code spans (the line ending becomes a space) or inside raw HTML tags (the text is kept verbatim).
- Not applied at the end of a paragraph or heading: trailing spaces are stripped and a final backslash stays literal.
- A single trailing space is a soft break; the soft-break path from the inline framework is unchanged.
- Works inside emphasis and links.

## Interfaces

- `inline.hard_break`: node production in the inline parser's line-ending handler.

## Programmatic Acceptance

Examples 641 and 642 place the break inside emphasis and are run by the inline integration story, since emphasis is not a declared dependency of this story.

=== AC inl011-ex636 ===
Intent: Two trailing spaces before a line ending produce a hard break.
Suite: scoped
Cite: sources/spec.txt:9251-9257
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "636"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex636 ===

=== AC inl011-ex637 ===
Intent: A trailing backslash before a line ending produces a hard break.
Suite: scoped
Cite: sources/spec.txt:9263-9269
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "637"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex637 ===

=== AC inl011-ex638 ===
Intent: More than two trailing spaces still produce a single hard break.
Suite: scoped
Cite: sources/spec.txt:9274-9280
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "638"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex638 ===

=== AC inl011-ex639 ===
Intent: Leading spaces on the line after a space-style hard break are dropped.
Suite: scoped
Cite: sources/spec.txt:9285-9291
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "639"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex639 ===

=== AC inl011-ex640 ===
Intent: Leading spaces on the line after a backslash-style hard break are dropped.
Suite: scoped
Cite: sources/spec.txt:9294-9300
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "640"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex640 ===

=== AC inl011-ex643 ===
Intent: A line ending with trailing spaces inside a code span is treated as a space, not a hard break.
Suite: scoped
Cite: sources/spec.txt:9326-9331
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "643"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex643 ===

=== AC inl011-ex644 ===
Intent: A trailing backslash inside a code span stays literal and does not break the line.
Suite: scoped
Cite: sources/spec.txt:9334-9339
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "644"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex644 ===

=== AC inl011-ex645 ===
Intent: Trailing spaces inside a raw HTML tag spanning two lines do not create a hard break.
Suite: scoped
Cite: sources/spec.txt:9344-9350
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "645"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex645 ===

=== AC inl011-ex646 ===
Intent: A backslash inside a raw HTML tag spanning two lines is kept verbatim and does not create a hard break.
Suite: scoped
Cite: sources/spec.txt:9353-9359
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "646"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex646 ===

=== AC inl011-ex647 ===
Intent: A backslash at the very end of a paragraph stays a literal backslash.
Suite: scoped
Cite: sources/spec.txt:9366-9370
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "647"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex647 ===

=== AC inl011-ex648 ===
Intent: Trailing spaces at the very end of a paragraph are stripped without producing a break.
Suite: scoped
Cite: sources/spec.txt:9373-9377
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "648"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex648 ===

=== AC inl011-ex649 ===
Intent: A backslash at the end of an ATX heading stays literal.
Suite: scoped
Cite: sources/spec.txt:9380-9384
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "649"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex649 ===

=== AC inl011-ex650 ===
Intent: Trailing spaces at the end of an ATX heading are stripped without producing a break.
Suite: scoped
Cite: sources/spec.txt:9387-9391
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$", "--number", "650"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl011-ex650 ===

## User Acceptance

- None.

## Guardrails

- No hard break at the end of a block; never inside code spans or raw HTML.
- Never edit the supplied read-only sources; never special-case spec examples; use no public Markdown implementation.
