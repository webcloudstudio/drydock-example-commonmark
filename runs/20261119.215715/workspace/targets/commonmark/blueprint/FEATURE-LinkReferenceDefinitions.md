---
drydock_blueprint_id: 88c19bfc-e634-4114-a316-bea4b875c9df
drydock_core_id: 88c19bfc-e634-4114-a316-bea4b875c9df
---
# FEATURE: Link Reference Definitions

| Field | Value |
|-------|-------|
| Version | 20261119 V1 |
| Description | Link reference definitions, the document-wide reference map, and shared link label, destination and title parsing. |

## Purpose

Detects link reference definitions at the start of paragraphs, builds the reference map used later by reference links and images, and exposes `linkparse` helpers shared with inline link parsing. Depends on the escape and entity modules.

## Behavior

- When a paragraph closes, its accumulated text is parsed for one or more definitions at its start. Each definition is: up to three spaces of indentation, a link label, a colon, optional spaces or tabs with at most one line ending, a link destination, optional spaces or tabs with at most one line ending, and an optional link title. The title must be separated from the destination by whitespace. Nothing else may follow on the line.
- Whatever remains after the definitions becomes the paragraph. If nothing remains, no paragraph is emitted. A definition cannot interrupt a paragraph, but it may follow other blocks and need not be followed by a blank line.
- If a title is present but fails to parse, or has trailing characters on its line, the definition is kept without a title only when the destination ends its line. Otherwise the whole candidate is not a definition.
- A title may span lines but must not contain a blank line.
- A paragraph that begins as a setext heading content keeps its definitions stripped first. The setext underline logic is delivered by `leaf-setext`.
- `linkparse` exposes label, destination and title parsing:
  - A link label starts at `[` and ends at the first unescaped `]`. It must have at least one character that is not whitespace, no unescaped `[` or `]`, and at most 999 characters.
  - A destination is either angle form (`<...>` with no line endings and no unescaped `<` or `>`, possibly empty) or bare form (a nonempty run that does not start with `<`, has no spaces or ASCII control characters, and has balanced unescaped parentheses; backslash-escaped parentheses allowed).
  - A title is double-quoted, single-quoted or parenthesized, with backslash-escaped delimiters allowed.
  - Destinations and titles have backslash escapes and entity references applied using `escape_processing` and `entity_decoding`.
- The reference map normalizes labels by stripping brackets, applying `str.casefold`, trimming spaces, tabs and line endings, and collapsing internal runs of whitespace to a single space. The first definition for a normalized label wins. Definitions inside containers affect the whole document.
- When rendering URLs (by later stories), percent-encode as the spec examples require: non-ASCII characters and backslashes and spaces are encoded, and existing percent escapes are preserved.
- This story's criteria cover examples whose expected output needs no reference link, inline, list, quote, code block or setext rendering. Examples needing reference links (194-198, 200, 202, 204-208, 219 and others) are gated by `inl-007` and `integration-block-sections`.

## Programmatic Acceptance

=== AC linkref-ex199 ===
Intent: Example 199 of the Link reference definitions section renders as the specification states; a title with a blank line is not a definition.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3262-3272
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "199"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex199 ===

=== AC linkref-ex201 ===
Intent: Example 201 of the Link reference definitions section renders as the specification states; the destination cannot be omitted.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3289-3296
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "201"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex201 ===

=== AC linkref-ex209 ===
Intent: Example 209 of the Link reference definitions section renders as the specification states; a lone definition produces no output.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3385-3388
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "209"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex209 ===

=== AC linkref-ex210 ===
Intent: Example 210 of the Link reference definitions section renders as the specification states; a multi-line label definition leaves the following paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3393-3400
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "210"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex210 ===

=== AC linkref-ex211 ===
Intent: Example 211 of the Link reference definitions section renders as the specification states; trailing characters after the title void the definition.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3406-3410
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "211"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex211 ===

=== AC linkref-ex212 ===
Intent: Example 212 of the Link reference definitions section renders as the specification states; a bad title on the next line leaves a title-less definition.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3415-3420
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "212"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex212 ===

=== AC linkref-ex215 ===
Intent: Example 215 of the Link reference definitions section renders as the specification states; a definition cannot interrupt a paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3455-3464
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Link reference definitions", "--number", "215"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC linkref-ex215 ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt` or `sources/full_test.sh`.
- Never use a public Markdown implementation or a third-party URL library; percent-encoding uses the Python standard library.
- Never special-case spec examples; label, destination and title parsing follow the spec grammar.
- Label matching uses the normalized form, never parsed inline content.
