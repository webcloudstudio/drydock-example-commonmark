---
drydock_blueprint_id: 360b4516-c870-4b2a-9328-ffe8fa3ea869
drydock_core_id: 360b4516-c870-4b2a-9328-ffe8fa3ea869
---
# FEATURE: Inline Links

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Inline links `[text](destination "title")` and the appendix look-for-link-or-image procedure that resolves `]`. |
| Phase       | 2 |

## Purpose

Implements the `look_for_link` procedure from the specification appendix ("look for link or image") and the inline-link form `[text](dest "title")`, so the executable `./commonmark` renders `<a href title>` elements from inline links. Delivers capabilities `look_for_link` and `inline.inline_link`.

## Behavior

- A `[` is pushed on the delimiter stack as a text node plus a stack entry (type `[`, active).
- On `]`, look backwards on the stack for the nearest `[` or `![` opener:
  - none found: emit literal `]`;
  - found but inactive: remove it from the stack and emit literal `]`;
  - found and active: parse ahead for the inline form. Reference forms are added by the Reference Links story through this same procedure.
- Inline form: `(`, optional spaces/tabs/at most one line ending, optional link destination, optional link title (separated from the destination by whitespace when both exist), optional whitespace, `)`. Destination and title parsing use the shared `linkparse` module (angle-bracket destinations, balanced unescaped parentheses, titles in `"..."`, `'...'` or `(...)`, backslash escapes and entity references decoded).
- On success: build a link node whose children are the inlines after the opener, run process emphasis with that opener as `stack_bottom`, remove the opener, and set every earlier `[` opener inactive so links never nest. An opener that was `![` does not deactivate earlier openers (image handling belongs to the Images story).
- On failure: remove the opener and emit literal `]`.
- No whitespace is allowed between `]` and `(`.
- Rendering: `href` is percent-encoded per the reference renderer (non-ASCII and unsafe characters encoded, existing `%XX` sequences and URL-reserved characters preserved), then HTML-escaped; `title` is HTML-escaped. A title attribute is omitted when no title is present.

## Interfaces

- `look_for_link`: inline-parser procedure invoked on `]`.
- `inline.inline_link`: link node production for the inline form.

## Programmatic Acceptance

This story gates the inline-link examples it can pass with the capabilities declared before it. The complete `Links` section mixes in images (examples 519 and 522) and is run in full by the inline integration story.

=== AC inl006-ex484 ===
Intent: A basic inline link with a destination and a double-quoted title renders as an anchor with href and title.
Suite: scoped
Cite: sources/spec.txt:7564-7568
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "484"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex484 ===

=== AC inl006-ex490 ===
Intent: A destination containing a bare space is not a link, but the same destination in angle brackets is handled by the following example.
Suite: scoped
Cite: sources/spec.txt:7610-7614
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "490"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex490 ===

=== AC inl006-ex494 ===
Intent: A destination in angle brackets may contain a closing parenthesis.
Suite: scoped
Cite: sources/spec.txt:7644-7648
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "494"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex494 ===

=== AC inl006-ex497 ===
Intent: Backslash-escaped parentheses are accepted inside a bare destination.
Suite: scoped
Cite: sources/spec.txt:7673-7677
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "497"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex497 ===

=== AC inl006-ex507 ===
Intent: Titles may be delimited by double quotes, single quotes, or parentheses.
Suite: scoped
Cite: sources/spec.txt:7776-7784
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "507"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex507 ===

=== AC inl006-ex512 ===
Intent: Spaces, tabs and one line ending are permitted around the destination and title.
Suite: scoped
Cite: sources/spec.txt:7844-7849
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "512"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex512 ===

=== AC inl006-ex517 ===
Intent: A backslash-escaped bracket inside link text does not unbalance the link text.
Suite: scoped
Cite: sources/spec.txt:7886-7890
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "517"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex517 ===

=== AC inl006-ex520 ===
Intent: Links cannot contain other links; the inner link wins and the outer brackets stay literal.
Suite: scoped
Cite: sources/spec.txt:7911-7915
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "520"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex520 ===

=== AC inl006-ex521 ===
Intent: Link nesting is prevented through emphasis as well, by deactivating earlier openers after a link forms.
Suite: scoped
Cite: sources/spec.txt:7918-7922
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "521"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex521 ===

=== AC inl006-ex523 ===
Intent: Link text grouping takes precedence over emphasis grouping when an emphasis delimiter is inside the brackets.
Suite: scoped
Cite: sources/spec.txt:7935-7939
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "523"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex523 ===

=== AC inl006-ex524 ===
Intent: An emphasis opener inside link text pairs with nothing outside the link, and the destination keeps its literal asterisk.
Suite: scoped
Cite: sources/spec.txt:7942-7946
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "524"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex524 ===

=== AC inl006-ex527 ===
Intent: A code span binds more tightly than link brackets, so a link-looking sequence inside backticks stays code.
Suite: scoped
Cite: sources/spec.txt:7969-7973
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "527"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl006-ex527 ===

## User Acceptance

- None.

## Guardrails

- Follow the appendix look-for-link-or-image algorithm directly; do not use any public Markdown implementation.
- Never edit `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt`, or `sources/full_test.sh`.
- Do not special-case spec examples.
- Reference-link forms and images are out of scope here; they extend the same procedure in their own stories.
