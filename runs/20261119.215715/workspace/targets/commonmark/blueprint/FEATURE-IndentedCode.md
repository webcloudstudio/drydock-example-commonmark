---
drydock_blueprint_id: ae5cecc0-863a-4e0e-b61b-322b29567ba4
drydock_core_id: ae5cecc0-863a-4e0e-b61b-322b29567ba4
---
# FEATURE: Indented Code

| Field | Value |
|-------|-------|
| Version | 20261119 V1 |
| Description | Indented code blocks: literal code chunks indented four columns, rendered as pre/code. |

## Purpose

Adds indented code blocks to the block parser (`commonmark_core.blocks`). The `commonmark` executable renders them for the CommonMark 0.31.2 "Indented code blocks" section.

## Behavior

- A line with four or more columns of indentation, counting tabs to 4-column stops, starts an indented chunk when it is not paragraph continuation text. An indented code block cannot interrupt a paragraph.
- A block is one or more chunks separated by blank lines. Each content line has four columns of indentation removed. Extra indentation, trailing spaces and tabs, and interior blank lines are preserved. Blank-line indentation beyond four columns is kept inside the block.
- Leading and trailing blank lines are not part of the block.
- A non-blank line with fewer than four columns of indentation ends the block immediately. A paragraph may follow with no blank line.
- The block has no info string. Content is literal, so it is not parsed as Markdown or inlines. Entities and escapes are not processed.
- Content is HTML-escaped (`&`, `<`, `>`, `"`). Output is `<pre><code>` followed by the content, with each line ending in a newline, followed by `</code></pre>`.
- Interactions are checked by later integration stories, not here. These include list-item indentation precedence, setext headings (example 115) and tab-expanded containers. Only examples that need no inline parsing, lists, setext headings or containers are gated by this story's criteria. Example 115 and the remaining list examples are gated by `integration-block-sections`.

## Programmatic Acceptance

=== AC indented-code-ex107 ===
Intent: Example 107 of the Indented code blocks section renders as the specification states.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1749-1756
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "107"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex107 ===

=== AC indented-code-ex110 ===
Intent: Example 110 of the Indented code blocks section renders as the specification states; code content is literal and escaped.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1797-1808
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "110"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex110 ===

=== AC indented-code-ex111 ===
Intent: Example 111 of the Indented code blocks section renders as the specification states; chunks separated by blank lines merge.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1813-1830
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "111"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex111 ===

=== AC indented-code-ex112 ===
Intent: Example 112 of the Indented code blocks section renders as the specification states; extra indentation is kept in interior blank lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1836-1845
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "112"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex112 ===

=== AC indented-code-ex113 ===
Intent: Example 113 of the Indented code blocks section renders as the specification states; indented code cannot interrupt a paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1851-1858
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "113"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex113 ===

=== AC indented-code-ex114 ===
Intent: Example 114 of the Indented code blocks section renders as the specification states; a paragraph may directly follow code.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1865-1872
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "114"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex114 ===

=== AC indented-code-ex116 ===
Intent: Example 116 of the Indented code blocks section renders as the specification states; the first line may carry more than four spaces.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1898-1905
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "116"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex116 ===

=== AC indented-code-ex117 ===
Intent: Example 117 of the Indented code blocks section renders as the specification states; surrounding blank lines are excluded.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1911-1920
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "117"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex117 ===

=== AC indented-code-ex118 ===
Intent: Example 118 of the Indented code blocks section renders as the specification states; trailing spaces are kept in the code content.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1925-1930
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Indented code blocks", "--number", "118"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC indented-code-ex118 ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt` or `sources/full_test.sh`.
- Never use a public Markdown implementation.
- Never special-case spec examples; the rules are implemented generally.
- Do not require inline, list, setext or container support for this story's behavior.
