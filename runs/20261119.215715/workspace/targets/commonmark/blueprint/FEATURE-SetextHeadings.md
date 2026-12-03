---
drydock_blueprint_id: fe4264c4-5de7-41f3-a840-d1ecacc4012a
drydock_core_id: fe4264c4-5de7-41f3-a840-d1ecacc4012a
---
# FEATURE: Setext Headings

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Converts a paragraph followed by a setext underline into a level 1 or level 2 heading. |

## Purpose

A setext heading is one or more lines of paragraph text followed by an underline made of `=` characters (level 1) or `-` characters (level 2). This story adds the setext rule to the block parser from `commonmark_core.blocks`. It provides `block.setext_heading`.

## Behavior

- An underline is a run of `=` or a run of `-` with at most three spaces of indentation. Only spaces or tabs may follow it, and it contains no internal spaces or tabs.
- The rule applies only when the open block in the current container is a paragraph. The underline must be a real continuation of that container, never a lazy continuation line. `> foo` followed by `---` gives a block quote and then a thematic break. `> foo`, `bar`, `===` stays one paragraph.
- Before conversion, link reference definitions at the start of the paragraph are extracted. If nothing remains, the underline is not a setext underline. A `---` line is then a thematic break. An `===` line is paragraph text.
- On conversion the paragraph becomes a heading, with `=` giving level 1 and `-` giving level 2. Its content is the paragraph lines joined, with leading and trailing spaces and tabs removed. The content may span multiple lines. Trailing spaces or a trailing backslash on the last line do not produce a hard break.
- A line that would start another block takes precedence over the underline reading. These blocks are a code fence, ATX heading, block quote, thematic break, list item, or HTML block. For example, `- foo` followed by `-----` is a list and then a thematic break. `---` directly after non-paragraph content is a thematic break.
- Four or more spaces of indentation on the underline make it paragraph continuation text. The first content line may have at most three spaces of indentation, otherwise it is indented code.
- A setext heading cannot be empty. `====` with no preceding paragraph is paragraph text.
- A heading renders as `<h1>...</h1>` or `<h2>...</h2>`.

## Scope Of This Story's Gate

The criteria below cover the examples of the `Setext headings` section that contain no inline constructs beyond plain text. Examples that need emphasis, code spans, raw HTML or escapes are gated by the later `integration-inline-sections` story, which runs the complete section. Those are examples 80, 81, 82, 90, 91, 102 and 106.

## Programmatic Acceptance

=== AC setext-ex-83 ===
Intent: An underline of any length makes a heading, so a long dash run gives an h2 and a single equals sign gives an h1.
Cite: sources/spec.txt:1387-1396
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "83"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-83 ===

=== AC setext-ex-84 ===
Intent: Heading text and underline may each be indented up to three spaces and need not line up with each other.
Cite: sources/spec.txt:1402-1415
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "84"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-84 ===

=== AC setext-ex-85 ===
Intent: Four spaces of indentation on the content line makes indented code, and the following dashes are a thematic break.
Cite: sources/spec.txt:1420-1433
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "85"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-85 ===

=== AC setext-ex-86 ===
Intent: An underline with up to three leading spaces and trailing spaces still makes a heading.
Cite: sources/spec.txt:1439-1444
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "86"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-86 ===

=== AC setext-ex-87 ===
Intent: An underline indented four spaces is paragraph continuation text, not an underline.
Cite: sources/spec.txt:1449-1455
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "87"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-87 ===

=== AC setext-ex-88 ===
Intent: An underline with internal spaces is not an underline, so the text stays a paragraph or becomes a thematic break.
Cite: sources/spec.txt:1460-1471
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "88"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-88 ===

=== AC setext-ex-89 ===
Intent: Trailing spaces on the content line do not create a hard break inside a heading.
Cite: sources/spec.txt:1476-1481
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "89"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-89 ===

=== AC setext-ex-92 ===
Intent: A dash underline after a block quote line is not a lazy continuation, so it becomes a thematic break outside the quote.
Cite: sources/spec.txt:1516-1524
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "92"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-92 ===

=== AC setext-ex-93 ===
Intent: An equals underline cannot be a lazy continuation line in a block quote and stays paragraph text.
Cite: sources/spec.txt:1527-1537
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "93"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-93 ===

=== AC setext-ex-94 ===
Intent: A dash line after a list item is a thematic break, not a setext underline for the item's paragraph.
Cite: sources/spec.txt:1540-1548
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "94"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-94 ===

=== AC setext-ex-95 ===
Intent: Without a blank line, a multi-line paragraph becomes the entire heading content.
Cite: sources/spec.txt:1555-1562
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "95"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-95 ===

=== AC setext-ex-96 ===
Intent: Setext headings and thematic breaks mix with no blank lines before or after them.
Cite: sources/spec.txt:1568-1580
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "96"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-96 ===

=== AC setext-ex-97 ===
Intent: A setext heading cannot be empty, so an underline after a blank line is paragraph text.
Cite: sources/spec.txt:1585-1590
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "97"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-97 ===

=== AC setext-ex-98 ===
Intent: Dash lines that follow a thematic break are themselves thematic breaks.
Cite: sources/spec.txt:1597-1603
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "98"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-98 ===

=== AC setext-ex-99 ===
Intent: A list item followed by a long dash line gives a list and a thematic break.
Cite: sources/spec.txt:1606-1614
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "99"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-99 ===

=== AC setext-ex-100 ===
Intent: An indented code block followed by dashes gives code and a thematic break, not a heading.
Cite: sources/spec.txt:1617-1624
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "100"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-100 ===

=== AC setext-ex-101 ===
Intent: A block quote followed by a long dash line gives a quote and a thematic break.
Cite: sources/spec.txt:1627-1635
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "101"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-101 ===

=== AC setext-ex-103 ===
Intent: A blank line after the first paragraph limits the heading to the following line, leaving paragraphs on each side.
Cite: sources/spec.txt:1672-1682
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "103"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-103 ===

=== AC setext-ex-104 ===
Intent: A thematic break surrounded by blank lines separates two paragraphs instead of forming a heading.
Cite: sources/spec.txt:1688-1700
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "104"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-104 ===

=== AC setext-ex-105 ===
Intent: A thematic break written with asterisks cannot be a setext underline, so it splits the paragraph.
Cite: sources/spec.txt:1706-1716
Suite: scoped
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import subprocess
import sys

result = subprocess.run(
    ["python3", "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "^Setext headings$", "--number", "105"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC setext-ex-105 ===

## User Acceptance

- None.

## Guardrails

- Do not modify anything under `sources/`.
- Do not special-case spec examples; implement the setext rule from the specification text.
- No public Markdown implementation may be used.
