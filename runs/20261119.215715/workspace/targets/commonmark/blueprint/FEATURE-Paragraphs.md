---
drydock_blueprint_id: 769e5697-34cf-471d-926b-fd47ff1e6b80
drydock_core_id: 769e5697-34cf-471d-926b-fd47ff1e6b80
---
# FEATURE: Paragraphs

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Phase 1 block-structure engine core loop with paragraphs and blank lines. |

## Purpose

Implement the line-by-line block engine in `commonmark_core.blocks`: a tree of open blocks, blank
lines closing blocks, and text appended to the last open paragraph. Render `<p>` elements with
escaped text.

## Behavior

- `parse_blocks(lines: list[str]) -> Document` processes lines in order; `Document.children` holds the top-level blocks.
- A run of non-blank lines that is not another block forms a paragraph. Its `raw_text` is its lines joined with `\n`, each line's leading spaces and tabs removed, and final spaces and tabs of the paragraph removed.
- A first line may be indented up to three spaces. Later lines may be indented any amount, because indented code cannot interrupt a paragraph.
- Blank lines (empty or only spaces and tabs) close the open paragraph and are otherwise ignored; leading and trailing blank lines are ignored.
- Rendering: `<p>` plus escaped text plus `</p>` and a newline. Inline parsing is pass-through until the inline stories land.
- The engine is structured as: container continuation matching, then new block starts, then remaining text. Later stories register block starts and container checks without restructuring the loop.

## Scope in this story

Examples of the `Paragraphs` section whose inputs need only paragraphs: 221 to 226. Example 227 needs indented code and example 228 needs hard line breaks, so they are gated by later stories and the integration stories.

## Programmatic Acceptance

=== AC paragraphs-block-tree ===
Intent: Blank lines separate paragraphs, and each paragraph's raw text has leading whitespace removed per line and trailing whitespace removed at the end.
Requires: executable=python3; scope=test

import os
import sys

sys.path.insert(0, os.getcwd())
from commonmark_core.blocks import parse_blocks

lines = ["  aaa", " bbb", "", "", "ccc  "]
doc = parse_blocks(lines)
assert [child.type for child in doc.children] == ["paragraph", "paragraph"]
first = "\n".join(line.strip(" \t") for line in lines[:2])
second = lines[4].strip(" \t")
assert doc.children[0].raw_text == first
assert doc.children[1].raw_text == second
=== END AC paragraphs-block-tree ===

=== AC paragraphs-ex-221 ===
Intent: Two paragraphs separated by one blank line render as two paragraphs (Paragraphs example 221).
Suite: scoped
Cite: sources/spec.txt:3547-3554
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "221"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-221 ===

=== AC paragraphs-ex-222 ===
Intent: Paragraphs may span several lines but not blank lines (Paragraphs example 222).
Suite: scoped
Cite: sources/spec.txt:3559-3570
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "222"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-222 ===

=== AC paragraphs-ex-223 ===
Intent: Multiple blank lines between paragraphs have no effect (Paragraphs example 223).
Suite: scoped
Cite: sources/spec.txt:3575-3583
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "223"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-223 ===

=== AC paragraphs-ex-224 ===
Intent: Leading spaces of paragraph lines are skipped (Paragraphs example 224).
Suite: scoped
Cite: sources/spec.txt:3588-3594
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "224"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-224 ===

=== AC paragraphs-ex-225 ===
Intent: Continuation lines may be indented any amount and the indentation is removed (Paragraphs example 225).
Suite: scoped
Cite: sources/spec.txt:3600-3608
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "225"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-225 ===

=== AC paragraphs-ex-226 ===
Intent: A first line indented three spaces is still a paragraph (Paragraphs example 226).
Suite: scoped
Cite: sources/spec.txt:3614-3620
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Paragraphs", "--number", "226"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC paragraphs-ex-226 ===

## User Acceptance

- None.

## Guardrails

- Do not special-case spec examples; behavior follows the paragraph rules of the specification.
- Do not modify files under `sources/`.
- The engine keeps the continuation-matching, new-block-start, remaining-text order so later container stories need no restructuring.
