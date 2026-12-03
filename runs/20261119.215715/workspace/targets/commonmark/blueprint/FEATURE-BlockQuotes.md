---
drydock_blueprint_id: bd9b9b3f-4b2a-45fe-aedf-c559bb4260de
drydock_core_id: bd9b9b3f-4b2a-45fe-aedf-c559bb4260de
---
# FEATURE: Block Quotes

| Field | Value |
|-------|-------|
| Version | 20261119 V1 |
| Description | Block quote container with the appendix continuation procedure and lazy continuation. |

## Purpose

Adds block quotes as the first container block in `commonmark_core.blocks`, using the appendix "Phase 1" procedure that later list stories extend.

## Behavior

- A block quote marker is up to three spaces of indentation, `>`, and one optional following space of indentation. A tab following `>` counts as columns to the next 4-column tab stop. One column is consumed as the optional space and the remainder stays as indentation for the content.
- Per line, first match continuation conditions on the open blocks from the document down, without closing unmatched blocks. Then look for new block starts. Unmatched blocks are closed only when a new block start arrives or when the line is not lazy continuation. Finally the remainder is added to the deepest open block.
- Lazy continuation applies only when the line, had it carried the markers, would be paragraph continuation text of an open paragraph. It never extends indented or fenced code, never starts a new list item marker, and never serves as a setext underline.
- A blank line ends a block quote, so blank lines separate consecutive quotes. Two quotes in a row without a blank line are one quote. A line with `>` and no content is a blank line inside the quote.
- Block quotes may interrupt paragraphs, may be empty (`<blockquote>\n</blockquote>`), and may nest arbitrarily. Any number of leading `>` markers of a nested quote may be omitted on a lazy line.
- Rendering is `<blockquote>`, a newline, rendered children, `</blockquote>`.
- A quote line indented four or more spaces is not a quote marker, so it is an indented code block.
- Examples involving lists (237), tab-expanded markers and cross-feature setext or list interplay are gated by `cont-list-items`, `cont-tabs` and `integration-block-sections`.

## Programmatic Acceptance

=== AC blockquote-ex230 ===
Intent: Example 230 of the Block quotes section renders as the specification states.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3722-3732
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "230"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex230 ===

=== AC blockquote-ex231 ===
Intent: Example 231 of the Block quotes section renders as the specification states; the space after the marker is optional.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3737-3747
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "231"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex231 ===

=== AC blockquote-ex232 ===
Intent: Example 232 of the Block quotes section renders as the specification states; markers may be indented up to three spaces.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3752-3762
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "232"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex232 ===

=== AC blockquote-ex233 ===
Intent: Example 233 of the Block quotes section renders as the specification states; four spaces of indentation give code, not a quote.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3767-3776
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "233"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex233 ===

=== AC blockquote-ex234 ===
Intent: Example 234 of the Block quotes section renders as the specification states; a paragraph continues lazily.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3782-3792
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "234"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex234 ===

=== AC blockquote-ex235 ===
Intent: Example 235 of the Block quotes section renders as the specification states; lazy and marked lines mix in one paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3798-3808
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "235"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex235 ===

=== AC blockquote-ex236 ===
Intent: Example 236 of the Block quotes section renders as the specification states; a thematic break line is not lazy continuation.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3822-3830
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "236"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex236 ===

=== AC blockquote-ex238 ===
Intent: Example 238 of the Block quotes section renders as the specification states; indented code is not extended lazily.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3860-3870
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "238"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex238 ===

=== AC blockquote-ex239 ===
Intent: Example 239 of the Block quotes section renders as the specification states; a fenced block is closed when the quote ends.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3873-3883
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "239"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex239 ===

=== AC blockquote-ex240 ===
Intent: Example 240 of the Block quotes section renders as the specification states; an over-indented marker line is lazy paragraph text.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3889-3897
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "240"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex240 ===

=== AC blockquote-ex241 ===
Intent: Example 241 of the Block quotes section renders as the specification states; a quote may be empty.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3913-3918
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "241"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex241 ===

=== AC blockquote-ex242 ===
Intent: Example 242 of the Block quotes section renders as the specification states; a quote of blank marker lines is empty.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3921-3928
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "242"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex242 ===

=== AC blockquote-ex243 ===
Intent: Example 243 of the Block quotes section renders as the specification states; initial and final blank lines are dropped.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3933-3941
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "243"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex243 ===

=== AC blockquote-ex244 ===
Intent: Example 244 of the Block quotes section renders as the specification states; a blank line separates two quotes.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3946-3957
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "244"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex244 ===

=== AC blockquote-ex245 ===
Intent: Example 245 of the Block quotes section renders as the specification states; consecutive marked lines form one quote.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3968-3976
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "245"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex245 ===

=== AC blockquote-ex246 ===
Intent: Example 246 of the Block quotes section renders as the specification states; a bare marker line separates paragraphs inside one quote.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3981-3990
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "246"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex246 ===

=== AC blockquote-ex247 ===
Intent: Example 247 of the Block quotes section renders as the specification states; a quote interrupts a paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3995-4003
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "247"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex247 ===

=== AC blockquote-ex248 ===
Intent: Example 248 of the Block quotes section renders as the specification states; no blank lines are needed around quotes.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4009-4021
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "248"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex248 ===

=== AC blockquote-ex249 ===
Intent: Example 249 of the Block quotes section renders as the specification states; laziness absorbs a following paragraph line.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4027-4035
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "249"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex249 ===

=== AC blockquote-ex250 ===
Intent: Example 250 of the Block quotes section renders as the specification states; a blank line ends the quote.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4038-4047
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "250"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex250 ===

=== AC blockquote-ex251 ===
Intent: Example 251 of the Block quotes section renders as the specification states; a bare marker line then plain text ends the quote.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4050-4059
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "251"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex251 ===

=== AC blockquote-ex252 ===
Intent: Example 252 of the Block quotes section renders as the specification states; nested quote markers may be omitted lazily.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4066-4078
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "252"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex252 ===

=== AC blockquote-ex253 ===
Intent: Example 253 of the Block quotes section renders as the specification states; mixed nesting depths join one paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4081-4095
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "253"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex253 ===

=== AC blockquote-ex254 ===
Intent: Example 254 of the Block quotes section renders as the specification states; the marker consumes one space, so five spaces make code.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:4103-4115
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Block quotes", "--number", "254"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC blockquote-ex254 ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt` or `sources/full_test.sh`.
- Never use a public Markdown implementation.
- Never special-case spec examples; the appendix continuation and laziness procedure is implemented generally.
- Never close unmatched open blocks before new block starts and lazy continuation have been considered.
