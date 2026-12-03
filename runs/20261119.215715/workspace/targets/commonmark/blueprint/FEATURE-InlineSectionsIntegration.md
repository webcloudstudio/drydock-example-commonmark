---
drydock_blueprint_id: 1c11dccd-8685-4536-907a-39cf18a779a1
drydock_core_id: 1c11dccd-8685-4536-907a-39cf18a779a1
---
# FEATURE: Inline Sections Integration

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Gates every complete inline-level corpus section, plus the setext section, once all inline capabilities exist. |

## Purpose

This is an assembly story. All block and inline capabilities now exist, so each corpus section that mixes in inline constructs runs complete with the supplied runner. Each section is its own criterion. Cross-feature defects they expose are fixed in the product, never in `sources/`.

The `Setext headings` section is included. Its examples that need emphasis, code spans, raw HTML or escapes could not run in the setext story, so this story is where they are first executed.

A direct check also confirms that every HTML5 named entity decodes to the value in the Python standard library table.

## Behavior

- Each listed section passes completely, using anchored selectors so only that section runs.
- Every named entity in `html.entities.html5` whose key ends with `;` renders as its decoded character, with `&`, `<`, `>` and `"` escaped in the output.

## Programmatic Acceptance

=== AC integ-setext ===
Intent: All examples of the setext headings section pass, including those using emphasis, code spans, raw HTML and escapes.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Setext headings$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-setext ===

=== AC integ-precedence ===
Intent: Block structure takes precedence over inline structure, as the precedence section shows.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Precedence$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-precedence ===

=== AC integ-inlines ===
Intent: Inlines are parsed left to right, so a code span closes before a stray backtick is read.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Inlines$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-inlines ===

=== AC integ-backslash-escapes ===
Intent: Backslash escapes work in text, URLs, titles, labels and info strings, and not in code, autolinks or raw HTML.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Backslash escapes$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-backslash-escapes ===

=== AC integ-entities ===
Intent: Entity and numeric character references decode in text, URLs, titles and info strings, and stay literal in code.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Entity and numeric character references$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-entities ===

=== AC integ-code-spans ===
Intent: Code spans open and close on equal-length backtick strings, with the documented space stripping and line ending handling.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Code spans$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-code-spans ===

=== AC integ-emphasis ===
Intent: Emphasis and strong emphasis follow the flanking-run rules and the delimiter-run algorithm.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Emphasis and strong emphasis$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-emphasis ===

=== AC integ-links ===
Intent: Inline links and full, collapsed and shortcut reference links resolve destinations, titles and labels correctly.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-links ===

=== AC integ-images ===
Intent: Images render with plain-text alt content for inline, reference, collapsed and shortcut forms.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-images ===

=== AC integ-autolinks ===
Intent: URI and email autolinks are recognised, and malformed ones are left as escaped text.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Autolinks$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-autolinks ===

=== AC integ-raw-html ===
Intent: Valid inline HTML tags, comments, instructions, declarations and CDATA pass through, and invalid ones are escaped.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Raw HTML$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-raw-html ===

=== AC integ-hard-breaks ===
Intent: Two trailing spaces or a backslash before a line ending give a hard break inside a block, but not at the block end or inside code and tags.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Hard line breaks$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-hard-breaks ===

=== AC integ-soft-breaks ===
Intent: Ordinary line endings become soft breaks, with spaces around them removed.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Soft line breaks$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-soft-breaks ===

=== AC integ-textual-content ===
Intent: Characters with no special meaning, including non-ASCII letters and repeated spaces, pass through as plain text.
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Textual content$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC integ-textual-content ===

=== AC integ-all-named-entities ===
Intent: Every HTML5 named entity in the standard library table, written as its own paragraph, renders as the decoded character.
Encoding: utf-8
Requires: executable=python3; scope=test

import html
import html.entities
import os
import re
import subprocess

program = os.path.abspath("commonmark")
table = {k: v for k, v in html.entities.html5.items() if k.endswith(";")}
names = sorted(table)
values = [table[n] for n in names]
source = "\n\n".join("&" + n for n in names) + "\n"
result = subprocess.run(
    [program], input=source, capture_output=True, text=True, encoding="utf-8",
)
print(result.stderr)
assert result.returncode == 0
bodies = re.findall(r"<p>(.*?)</p>", result.stdout, re.S)
print(len(names), "entities,", len(bodies), "paragraphs")
assert len(bodies) == len(values)
bad = [(n, v, b) for n, v, b in zip(names, values, bodies) if html.unescape(b) != v]
print(len(bad), "mismatches")
for item in bad[:20]:
    print(repr(item))
assert not bad
=== END AC integ-all-named-entities ===

## User Acceptance

- None.

## Guardrails

- Do not modify anything under `sources/`.
- Do not filter the corpus or special-case examples; fix the product behavior instead.
- The entity table must come from the Python standard library or a vendored copy, never a Markdown library.
