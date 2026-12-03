---
drydock_blueprint_id: 54a79dfd-564a-4600-beb7-eb58f1090be9
drydock_core_id: 54a79dfd-564a-4600-beb7-eb58f1090be9
---
# FEATURE: ATX Headings

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | ATX heading block start rendered as `<h1>` to `<h6>`. |

## Purpose

Add ATX headings to the block engine.

## Behavior

- Up to three spaces of indentation, then 1 to 6 `#` characters, then a space, a tab, or the end of the line. Seven or more `#`, or no separator, is not a heading.
- An optional closing sequence of `#` characters must be preceded by a space or tab and followed only by spaces or tabs. A backslash-escaped `#` is content, not part of a closing sequence. A `#` sequence followed by other text is content.
- Contents are stripped of leading and trailing spaces and tabs and handed to inline parsing (pass-through until inline stories land). The backslash of an escaped `#` stays in the content text.
- Empty headings are allowed and ATX headings interrupt paragraphs and need no blank lines.
- `commonmark_core.blocks.parse_atx_heading(line: str)` returns `(level, content)` for a heading line, or `None` when the line is not one.
- Rendered as `<hN>content</hN>`.

## Scope in this story

Examples of `ATX headings` needing only headings and paragraphs: 62 to 64, 67, 68, 70 to 75, 78 and 79. Examples 65, 66 and 76 need backslash escapes or emphasis, 69 needs indented code, and 77 needs thematic breaks; those are gated by later stories and the integration stories.

## Programmatic Acceptance

=== AC atx-parse-function ===
Intent: The heading parser returns level and trimmed content for valid headings, keeps an escaped closing hash as content, and rejects non-headings.
Requires: executable=python3; scope=test

import os
import sys

sys.path.insert(0, os.getcwd())
from commonmark_core.blocks import parse_atx_heading

assert parse_atx_heading("## foo ##") == (2, "foo")
assert parse_atx_heading("   # foo") == (1, "foo")
assert parse_atx_heading("#") == (1, "")
assert parse_atx_heading("# foo#") == (1, "foo#")
assert parse_atx_heading("### foo ### b") == (3, "foo ### b")
assert parse_atx_heading("####### foo") is None
assert parse_atx_heading("#5 bolt") is None
assert parse_atx_heading("    # foo") is None

bs = chr(92)
body = "foo " + bs + "###"
assert parse_atx_heading("### " + body) == (3, body)
assert parse_atx_heading(bs + "## foo") is None
=== END AC atx-parse-function ===

=== AC atx-ex-62 ===
Intent: One to six hash characters make heading levels one to six (ATX headings example 62).
Suite: scoped
Cite: sources/spec.txt:1112-1126
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "62"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-62 ===

=== AC atx-ex-63 ===
Intent: Seven hash characters are not a heading (ATX headings example 63).
Suite: scoped
Cite: sources/spec.txt:1131-1135
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "63"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-63 ===

=== AC atx-ex-64 ===
Intent: A hash without a following space is not a heading (ATX headings example 64).
Suite: scoped
Cite: sources/spec.txt:1146-1153
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "64"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-64 ===

=== AC atx-ex-67 ===
Intent: Leading and trailing spaces around heading content are ignored (ATX headings example 67).
Suite: scoped
Cite: sources/spec.txt:1176-1180
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "67"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-67 ===

=== AC atx-ex-68 ===
Intent: Up to three spaces of indentation are allowed before a heading (ATX headings example 68).
Suite: scoped
Cite: sources/spec.txt:1185-1193
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "68"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-68 ===

=== AC atx-ex-70 ===
Intent: A four-space-indented hash line after a paragraph line is paragraph continuation (ATX headings example 70).
Suite: scoped
Cite: sources/spec.txt:1206-1212
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "70"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-70 ===

=== AC atx-ex-71 ===
Intent: An optional closing hash sequence is removed from heading content (ATX headings example 71).
Suite: scoped
Cite: sources/spec.txt:1217-1223
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "71"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-71 ===

=== AC atx-ex-72 ===
Intent: The closing sequence need not match the opening length (ATX headings example 72).
Suite: scoped
Cite: sources/spec.txt:1228-1234
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "72"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-72 ===

=== AC atx-ex-73 ===
Intent: Spaces after the closing sequence are allowed (ATX headings example 73).
Suite: scoped
Cite: sources/spec.txt:1239-1243
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "73"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-73 ===

=== AC atx-ex-74 ===
Intent: A hash sequence followed by other text is heading content, not a closing sequence (ATX headings example 74).
Suite: scoped
Cite: sources/spec.txt:1250-1254
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "74"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-74 ===

=== AC atx-ex-75 ===
Intent: A closing hash must be preceded by a space or tab (ATX headings example 75).
Suite: scoped
Cite: sources/spec.txt:1259-1263
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "75"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-75 ===

=== AC atx-ex-78 ===
Intent: Headings interrupt paragraphs without blank lines (ATX headings example 78).
Suite: scoped
Cite: sources/spec.txt:1294-1302
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "78"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-78 ===

=== AC atx-ex-79 ===
Intent: Empty ATX headings render empty heading elements (ATX headings example 79).
Suite: scoped
Cite: sources/spec.txt:1307-1315
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "ATX headings", "--number", "79"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC atx-ex-79 ===

## User Acceptance

- None.

## Guardrails

- Do not special-case spec examples.
- Do not modify files under `sources/`.
- Heading content is handed to the inline parser; this story does not implement emphasis or escape processing itself.
