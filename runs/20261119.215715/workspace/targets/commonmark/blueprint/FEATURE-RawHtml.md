---
drydock_blueprint_id: 9934431c-af2d-4e6e-9622-843f1c800955
drydock_core_id: 9934431c-af2d-4e6e-9622-843f1c800955
---
# FEATURE: Raw HTML

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Inline HTML tags recognized per the spec grammar and passed through verbatim. |

## Purpose

Register inline handling of `<` for raw HTML tags per the CommonMark 0.31.2 "Raw HTML" section.

## Status

Planned. Phase 2.

## Trigger

The inline scanner meets `<` and the autolink handler did not match.

## Sequence

Match, at the current position, one of the following, and emit the matched text unchanged as an
`html` inline node:

1. Open tag: `<`, a tag name (ASCII letter then letters, digits or hyphens), zero or more
   attributes, optional spaces, tabs and up to one line ending, an optional `/`, then `>`.
   An attribute is whitespace (spaces, tabs, up to one line ending), an attribute name (ASCII letter,
   `_` or `:` followed by letters, digits, `_`, `.`, `:`, `-`) and an optional value specification:
   optional whitespace, `=`, optional whitespace, and an unquoted value (nonempty, none of whitespace,
   `"`, `'`, `=`, `<`, `>`, backtick), a single-quoted value or a double-quoted value.
2. Closing tag: `</`, a tag name, optional whitespace with up to one line ending, `>`.
3. Comment: `<!-->`, `<!--->`, or `<!--` followed by text not containing `-->` and then `-->`.
4. Processing instruction: `<?` up to the first `?>`.
5. Declaration: `<!`, an ASCII letter, characters up to the first `>`.
6. CDATA section: `<![CDATA[` up to the first `]]>`.

If none match, the `<` is emitted as escaped text (`&lt;`). Backslash escapes and entity
references are not processed inside tags; text between tags is processed normally. Line endings
inside a tag are kept verbatim.

## Interface

- Handler logic for `<` registered via `register_handler`.
- Node kind `html` with a literal string.

## Routes

- None.

## Reads

- Subject text of the current leaf block.

## Writes

- An `html` inline node.

## Programmatic Acceptance

=== AC rh-ex615 ===
Intent: Simple open tags are passed through as raw HTML (spec example 615).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9041-9045

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "615"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex615 ===

=== AC rh-ex616 ===
Intent: Self-closing tags are recognized (spec example 616).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9050-9054

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "616"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex616 ===

=== AC rh-ex617 ===
Intent: Whitespace, including a line ending, is allowed inside tags (spec example 617).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9059-9065

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "617"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex617 ===

=== AC rh-ex618 ===
Intent: Tags with quoted and unquoted attributes across a line ending are recognized (spec example 618).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9070-9076

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "618"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex618 ===

=== AC rh-ex619 ===
Intent: Custom tag names with hyphens are accepted (spec example 619).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9081-9085

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "619"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex619 ===

=== AC rh-ex620 ===
Intent: Tag names must start with a letter, so numeric or underscore names stay text (spec example 620).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9090-9094

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "620"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex620 ===

=== AC rh-ex621 ===
Intent: An illegal attribute name makes the tag text, not HTML (spec example 621).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9099-9103

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "621"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex621 ===

=== AC rh-ex622 ===
Intent: Illegal attribute values make tags text (spec example 622).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9108-9112

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "622"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex622 ===

=== AC rh-ex623 ===
Intent: Illegal whitespace in tags makes them text (spec example 623).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9117-9127

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "623"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex623 ===

=== AC rh-ex624 ===
Intent: Missing whitespace between attributes makes the tag text (spec example 624).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9132-9136

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "624"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex624 ===

=== AC rh-ex625 ===
Intent: Closing tags are recognized, including trailing whitespace before the bracket (spec example 625).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9141-9145

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "625"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex625 ===

=== AC rh-ex626 ===
Intent: A closing tag with attributes is not valid HTML and stays text (spec example 626).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9150-9154

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "626"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex626 ===

=== AC rh-ex627 ===
Intent: A comment containing hyphens and a line ending is passed through (spec example 627).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9159-9165

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "627"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex627 ===

=== AC rh-ex628 ===
Intent: The short comment forms are recognized and the trailing text is escaped (spec example 628).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9167-9174

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "628"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex628 ===

=== AC rh-ex629 ===
Intent: A processing instruction is passed through (spec example 629).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9179-9183

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "629"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex629 ===

=== AC rh-ex630 ===
Intent: A declaration is passed through (spec example 630).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9188-9192

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "630"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex630 ===

=== AC rh-ex631 ===
Intent: A CDATA section is passed through (spec example 631).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9197-9201

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "631"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex631 ===

=== AC rh-ex632 ===
Intent: Entity references inside an HTML attribute are preserved verbatim (spec example 632).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9207-9211

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "632"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex632 ===

=== AC rh-ex633 ===
Intent: Backslash escapes do not apply inside HTML attributes (spec example 633).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9216-9220

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "633"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex633 ===

=== AC rh-ex634 ===
Intent: A backslash cannot escape the closing quote of an attribute value, so the tag is text (spec example 634).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9223-9227

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Raw HTML", "--number", "634"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC rh-ex634 ===

## User Acceptance

- None.

## Guardrails

- Never use a public Markdown implementation.
- Matched tags are output verbatim; non-matching `<` is escaped.
- Do not special-case spec examples or edit the supplied runner assets under `sources/`.
- Do not require block quotes in this story; example 635 is gated by the later integration story.
