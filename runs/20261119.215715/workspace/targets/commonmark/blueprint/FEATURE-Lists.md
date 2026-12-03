---
drydock_blueprint_id: edbdf2c6-84f7-4ffb-9b62-193f5b33fed2
drydock_core_id: edbdf2c6-84f7-4ffb-9b62-193f5b33fed2
---
# FEATURE: Lists

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Group list items into lists and decide tight versus loose rendering. |
| Depends On  | FEATURE-ListItems.md |
| Provides    | container.list |
| Phase       | 1 |

## Purpose

Complete the spec section `Lists`: list types, start numbers, blank-line handling between items, and tight/loose rendering. It also gates the `List items` examples that need loose-list detection.

## Behavior

- Consecutive items of the same type form one list. Bullet items must use the same bullet character, and ordered items must use the same delimiter. Changing either starts a new list.
- Items may be separated by any number of blank lines and need not be indented equally. The start number comes from the first item.
- A list is loose if any two of its items are separated by a blank line, or if any item directly contains two block-level children with a blank line between them.
  - Blank lines inside nested lists, fenced code, or block quotes do not count.
  - A trailing blank line at the end of an item before the next sibling does count.
- Otherwise the list is tight.
- In tight lists, paragraph children of items render without `<p>` tags. In loose lists they keep `<p>`.
- Rendering is `<ul>` or `<ol start="N">` (start omitted when 1), then `<li>`, with the spec's exact newline layout.
- Link reference definitions inside items follow the spec. A definition-only paragraph disappears but the blank line still counts for looseness.

## Programmatic Acceptance

=== AC lists-ex-308 ===
Intent: Example 308: any number of blank lines between items makes the list loose.
Suite: scoped
Cite: sources/spec.txt:5406-5425
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "308"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-308 ===

=== AC lists-ex-309 ===
Intent: Example 309: a blank line inside a deeply nested item loosens only the innermost list.
Suite: scoped
Cite: sources/spec.txt:5427-5449
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "309"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-309 ===

=== AC lists-ex-313 ===
Intent: Example 313: items at different indentation separated by blank lines form one loose list.
Suite: scoped
Cite: sources/spec.txt:5530-5548
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "313"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-313 ===

=== AC lists-ex-315 ===
Intent: Example 315: a loose list followed by a four-space-indented line that becomes indented code.
Suite: scoped
Cite: sources/spec.txt:5574-5591
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "315"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-315 ===

=== AC lists-ex-316 ===
Intent: Example 316: one blank line between two of the items makes the whole list loose.
Suite: scoped
Cite: sources/spec.txt:5597-5614
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "316"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-316 ===

=== AC lists-ex-317 ===
Intent: Example 317: an empty second item with a following blank line yields a loose list.
Suite: scoped
Cite: sources/spec.txt:5619-5634
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "317"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-317 ===

=== AC lists-ex-318 ===
Intent: Example 318: a blank line between two paragraphs inside one item makes the list loose.
Suite: scoped
Cite: sources/spec.txt:5641-5660
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "318"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-318 ===

=== AC lists-ex-326 ===
Intent: Example 326: a fenced code block and a paragraph separated by a blank line make the list loose.
Suite: scoped
Cite: sources/spec.txt:5805-5819
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "326"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-326 ===

=== AC lists-ex-327 ===
Intent: Example 327: the outer list is loose while the inner list stays tight.
Suite: scoped
Cite: sources/spec.txt:5824-5839
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "327"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-327 ===

=== AC lists-ex-328 ===
Intent: Example 328: a blank line between top-level items makes the outer list loose while sublists stay tight.
Suite: scoped
Cite: sources/spec.txt:5842-5867
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$", "--number", "328"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC lists-ex-328 ===

=== AC list-items-loose-ex-256 ===
Intent: Example 256: an ordered item holding a paragraph, indented code and a block quote is loose.
Suite: scoped
Cite: sources/spec.txt:4179-4198
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "256"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-256 ===

=== AC list-items-loose-ex-258 ===
Intent: Example 258: a paragraph indented two spaces joins the bullet item and makes it loose.
Suite: scoped
Cite: sources/spec.txt:4224-4235
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "258"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-258 ===

=== AC list-items-loose-ex-260 ===
Intent: Example 260: a continuation paragraph indented six spaces under an indented marker joins the item.
Suite: scoped
Cite: sources/spec.txt:4251-4262
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "260"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-260 ===

=== AC list-items-loose-ex-261 ===
Intent: Example 261: a list item inside nested block quotes takes a continuation paragraph at the correct column.
Suite: scoped
Cite: sources/spec.txt:4273-4288
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "261"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-261 ===

=== AC list-items-loose-ex-264 ===
Intent: Example 264: an item may contain blocks separated by more than one blank line.
Suite: scoped
Cite: sources/spec.txt:4332-4344
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "264"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-264 ===

=== AC list-items-loose-ex-265 ===
Intent: Example 265: an item containing a paragraph, fenced code, a paragraph and a block quote.
Suite: scoped
Cite: sources/spec.txt:4349-4371
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "265"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-265 ===

=== AC list-items-loose-ex-266 ===
Intent: Example 266: indented code inside an item preserves its interior blank lines.
Suite: scoped
Cite: sources/spec.txt:4377-4395
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "266"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-266 ===

=== AC list-items-loose-ex-272 ===
Intent: Example 272: indented code in an item needs six spaces after a paragraph.
Suite: scoped
Cite: sources/spec.txt:4460-4472
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "272"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-272 ===

=== AC list-items-loose-ex-273 ===
Intent: Example 273: indented code in an item with a two-digit marker needs eleven spaces.
Suite: scoped
Cite: sources/spec.txt:4477-4489
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "273"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-273 ===

=== AC list-items-loose-ex-275 ===
Intent: Example 275: an item that starts with indented code needs only one space after the marker.
Suite: scoped
Cite: sources/spec.txt:4511-4527
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "275"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-275 ===

=== AC list-items-loose-ex-276 ===
Intent: Example 276: an extra space after the marker becomes a space inside the leading code block.
Suite: scoped
Cite: sources/spec.txt:4533-4549
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "276"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-276 ===

=== AC list-items-loose-ex-279 ===
Intent: Example 279: removing excess indentation lets the item rule apply, giving a loose two-paragraph item.
Suite: scoped
Cite: sources/spec.txt:4587-4598
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "279"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-279 ===

=== AC list-items-loose-ex-288 ===
Intent: Example 288: an ordered list indented one space with mixed contents.
Suite: scoped
Cite: sources/spec.txt:4745-4764
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "288"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-288 ===

=== AC list-items-loose-ex-289 ===
Intent: Example 289: an ordered list indented two spaces with mixed contents.
Suite: scoped
Cite: sources/spec.txt:4769-4788
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "289"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-289 ===

=== AC list-items-loose-ex-290 ===
Intent: Example 290: an ordered list indented three spaces with mixed contents.
Suite: scoped
Cite: sources/spec.txt:4793-4812
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "290"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-290 ===

=== AC list-items-loose-ex-292 ===
Intent: Example 292: lazy continuation line in an indented list whose later blocks stay in the item.
Suite: scoped
Cite: sources/spec.txt:4847-4866
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^List items$", "--number", "292"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC list-items-loose-ex-292 ===

## User Acceptance

- None.

## Guardrails

- No public Markdown implementation is used.
- Lists examples 310 and 311 (HTML comments), 319 (link reference definition) and 320-325 (inline-free tightness cases) run in the integration stories. Examples 306 and 312 and the other tight cases are covered there too. No case is dropped.
- Staged assets under `sources/` are never modified.
- Spec examples are never special-cased.
