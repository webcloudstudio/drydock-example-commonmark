---
drydock_blueprint_id: f077bf1a-51cc-4fbe-87cf-b1b62a6d2b35
drydock_core_id: f077bf1a-51cc-4fbe-87cf-b1b62a6d2b35
---
# FEATURE: List Items

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Recognize bullet and ordered list items, their content indentation, blank-line starts, and lazy continuation. |
| Depends On  | FEATURE-BlockQuotes.md, FEATURE-ThematicBreaks.md, FEATURE-IndentedCode.md, FEATURE-FencedCode.md |
| Provides    | container.list_item |
| Phase       | 1 |

## Purpose

Add list items to the block parser (`commonmark_core.blocks`). Covers the spec section `List items` (rules 1-6, including sublists) except example 302, which needs setext headings and is gated by an integration story.

## Behavior

- Bullet markers are `-`, `+`, `*`. Ordered markers are 1-9 digits followed by `.` or `)`. The marker may be indented up to three spaces and must be followed by at least one space or tab, or by the end of the line.
- Content offset is W+N, where W is the marker width and N is 1-4 spaces after it. If five or more spaces follow, the content starts with an indented code block and N is 1. If the rest of the line is blank, the item starts with a blank line, continuation needs W+1 indentation, and at most one leading blank line is allowed.
- A continuation line needs the content indentation, computed relative to the enclosing containers with tab stops of 4. Blank lines need no indentation.
- A thematic break takes precedence over a list item.
- A list item can interrupt a paragraph only if it is not empty and, when ordered, starts at 1.
- Lazy continuation applies to lines that are paragraph continuation text, including inside nested block quotes and lists.
- Items may contain any block: paragraphs, headings, code, block quotes, nested lists.
- The ordered start number is recorded.
- This story creates the list container. Consecutive items of the same type (same bullet character, or same ordered delimiter) join one list, and a change of type starts a new list. Output uses `<ul>`/`<ol>` and `<li>`. `start="N"` is emitted when N is not 1.
- Lists render tight by default here. Loose-list detection belongs to FEATURE-Lists.md.

## Programmatic Acceptance

=== AC list-items-ex-257 ===
Intent: Example 257: a paragraph indented one space under a bullet is outside the item.
Suite: scoped
Cite: sources/spec.txt:4212-4221
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "257"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-257 ===

=== AC list-items-ex-259 ===
Intent: Example 259: content indented five columns after a wide-gap marker is an indented code block.
Suite: scoped
Cite: sources/spec.txt:4238-4248
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "259"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-259 ===

=== AC list-items-ex-262 ===
Intent: Example 262: a paragraph not indented past the block quote marker is outside the list item.
Suite: scoped
Cite: sources/spec.txt:4300-4313
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "262"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-262 ===

=== AC list-items-ex-267 ===
Intent: Example 267: a nine-digit start number is accepted and rendered as the start attribute.
Suite: scoped
Cite: sources/spec.txt:4399-4405
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "267"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-267 ===

=== AC list-items-ex-269 ===
Intent: Example 269: start number 0 is a valid ordered list start.
Suite: scoped
Cite: sources/spec.txt:4417-4423
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "269"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-269 ===

=== AC list-items-ex-270 ===
Intent: Example 270: leading zeros in the start number are dropped in the start attribute.
Suite: scoped
Cite: sources/spec.txt:4426-4432
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "270"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-270 ===

=== AC list-items-ex-278 ===
Intent: Example 278: a less-indented paragraph after a wide-gap item ends the item.
Suite: scoped
Cite: sources/spec.txt:4570-4579
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "278"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-278 ===

=== AC list-items-ex-280 ===
Intent: Example 280: items starting with a blank line take their content from the following indented lines.
Suite: scoped
Cite: sources/spec.txt:4614-4635
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "280"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-280 ===

=== AC list-items-ex-281 ===
Intent: Example 281: spaces after a marker on a blank-start item do not change the required indentation.
Suite: scoped
Cite: sources/spec.txt:4640-4647
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "281"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-281 ===

=== AC list-items-ex-282 ===
Intent: Example 282: an item may begin with at most one blank line.
Suite: scoped
Cite: sources/spec.txt:4654-4663
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "282"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-282 ===

=== AC list-items-ex-283 ===
Intent: Example 283: an empty bullet item between two items renders an empty li.
Suite: scoped
Cite: sources/spec.txt:4668-4678
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "283"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-283 ===

=== AC list-items-ex-284 ===
Intent: Example 284: spaces after the marker of an empty item do not matter.
Suite: scoped
Cite: sources/spec.txt:4683-4693
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "284"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-284 ===

=== AC list-items-ex-285 ===
Intent: Example 285: an empty ordered list item between two items.
Suite: scoped
Cite: sources/spec.txt:4698-4708
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "285"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-285 ===

=== AC list-items-ex-286 ===
Intent: Example 286: a list may consist of a single empty item.
Suite: scoped
Cite: sources/spec.txt:4713-4719
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "286"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-286 ===

=== AC list-items-ex-293 ===
Intent: Example 293: indentation partially removed on a continuation line is still lazy continuation.
Suite: scoped
Cite: sources/spec.txt:4871-4879
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "293"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-293 ===

=== AC list-items-ex-294 ===
Intent: Example 294: lazy continuation through nested block quote, list, and block quote.
Suite: scoped
Cite: sources/spec.txt:4884-4898
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "294"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-294 ===

=== AC list-items-ex-295 ===
Intent: Example 295: the same nesting with the outer block quote marker repeated on the continuation line.
Suite: scoped
Cite: sources/spec.txt:4901-4915
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "295"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-295 ===

=== AC list-items-ex-296 ===
Intent: Example 296: each sublist level needs two spaces of indentation.
Suite: scoped
Cite: sources/spec.txt:4929-4950
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "296"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-296 ===

=== AC list-items-ex-297 ===
Intent: Example 297: one space of extra indentation is not enough for a sublist, so all items are siblings.
Suite: scoped
Cite: sources/spec.txt:4955-4967
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "297"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-297 ===

=== AC list-items-ex-298 ===
Intent: Example 298: a wider ordered marker needs four spaces for a sublist.
Suite: scoped
Cite: sources/spec.txt:4972-4983
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "298"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-298 ===

=== AC list-items-ex-299 ===
Intent: Example 299: three spaces is not enough, so the bullet starts a separate list after an ordered list.
Suite: scoped
Cite: sources/spec.txt:4988-4998
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "299"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-299 ===

=== AC list-items-ex-300 ===
Intent: Example 300: a list may be the first block of a list item.
Suite: scoped
Cite: sources/spec.txt:5003-5013
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "300"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-300 ===

=== AC list-items-ex-301 ===
Intent: Example 301: three markers on one line nest ordered, bullet, and ordered lists with start 2.
Suite: scoped
Cite: sources/spec.txt:5016-5030
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "301"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-ex-301 ===

## User Acceptance

- None.

## Guardrails

- No public Markdown implementation is used.
- Examples 256, 258, 260, 261, 264, 265, 266, 272, 273, 275, 276, 279, 288, 289, 290 and 292 need loose-list detection and are gated by FEATURE-Lists.md. Example 302 needs setext headings and is gated by the integration stories. No case is dropped.
- Staged assets under `sources/` are never modified.
- Spec examples are never special-cased.
