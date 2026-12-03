---
drydock_blueprint_id: 399afcea-1de8-47aa-bff4-09d8d6cf5a7f
drydock_core_id: 399afcea-1de8-47aa-bff4-09d8d6cf5a7f
---
# FEATURE: Thematic Breaks

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Thematic break block start rendered as `<hr />`. |

## Purpose

Add the thematic break block start to the block engine.

## Behavior

- A line with up to three spaces of indentation, then three or more matching `-`, `_` or `*` characters, each optionally followed by spaces or tabs, and nothing else, is a thematic break. Four or more spaces of indentation is not a break.
- It may interrupt a paragraph and needs no surrounding blank lines.
- Rendered as `<hr />`.
- `commonmark_core.blocks.is_thematic_break(line: str) -> bool` is the shared predicate. Later stories use it to give breaks precedence over list items and to exclude breaks from setext underline handling.

## Scope in this story

Examples of `Thematic breaks` needing only breaks and paragraphs: 43 to 47, 49 to 55, and 58. Examples 48, 56, 57, 59, 60 and 61 need indented code, emphasis, lists or setext headings and are gated later.

## Programmatic Acceptance

=== AC thematic-predicate ===
Intent: The predicate accepts three or more matching marker characters with optional spacing and rejects too few, mixed, extra-text, or four-space-indented lines.
Requires: executable=python3; scope=test

import os
import sys

sys.path.insert(0, os.getcwd())
from commonmark_core.blocks import is_thematic_break

for c in "-_*":
    assert is_thematic_break(c * 3) is True
    assert is_thematic_break(c * 30) is True
    assert is_thematic_break("   " + c * 3) is True
    assert is_thematic_break(" " + " ".join([c, c, c]) + "   ") is True
    assert is_thematic_break(c * 2) is False
    assert is_thematic_break("    " + c * 3) is False
    assert is_thematic_break(c * 3 + "a") is False
    assert is_thematic_break("a" + c * 3) is False
assert is_thematic_break("-*-") is False
assert is_thematic_break("+++") is False
=== END AC thematic-predicate ===

=== AC thematic-ex-43 ===
Intent: Lines of three asterisks, dashes, and underscores each render a horizontal rule (Thematic breaks example 43).
Suite: scoped
Cite: sources/spec.txt:879-887
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "43"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-43 ===

=== AC thematic-ex-44 ===
Intent: Plus signs are the wrong character and stay a paragraph (Thematic breaks example 44).
Suite: scoped
Cite: sources/spec.txt:892-896
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "44"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-44 ===

=== AC thematic-ex-45 ===
Intent: Equals signs are the wrong character and stay a paragraph (Thematic breaks example 45).
Suite: scoped
Cite: sources/spec.txt:899-903
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "45"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-45 ===

=== AC thematic-ex-46 ===
Intent: Two-character runs are not enough for a break (Thematic breaks example 46).
Suite: scoped
Cite: sources/spec.txt:908-916
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "46"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-46 ===

=== AC thematic-ex-47 ===
Intent: Up to three spaces of indentation are allowed before a break (Thematic breaks example 47).
Suite: scoped
Cite: sources/spec.txt:921-929
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "47"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-47 ===

=== AC thematic-ex-49 ===
Intent: Four-space-indented asterisks after a paragraph line are paragraph continuation, not a break (Thematic breaks example 49).
Suite: scoped
Cite: sources/spec.txt:942-948
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "49"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-49 ===

=== AC thematic-ex-50 ===
Intent: A long run of underscores is a single break (Thematic breaks example 50).
Suite: scoped
Cite: sources/spec.txt:953-957
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "50"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-50 ===

=== AC thematic-ex-51 ===
Intent: Spaces between dashes are allowed in a break (Thematic breaks example 51).
Suite: scoped
Cite: sources/spec.txt:962-966
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "51"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-51 ===

=== AC thematic-ex-52 ===
Intent: Irregular spacing between asterisks is allowed in a break (Thematic breaks example 52).
Suite: scoped
Cite: sources/spec.txt:969-973
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "52"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-52 ===

=== AC thematic-ex-53 ===
Intent: Wide spacing between dashes is allowed in a break (Thematic breaks example 53).
Suite: scoped
Cite: sources/spec.txt:976-980
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "53"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-53 ===

=== AC thematic-ex-54 ===
Intent: Trailing spaces after the characters are allowed (Thematic breaks example 54).
Suite: scoped
Cite: sources/spec.txt:985-989
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "54"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-54 ===

=== AC thematic-ex-55 ===
Intent: Any other character on the line prevents a break and leaves paragraphs (Thematic breaks example 55).
Suite: scoped
Cite: sources/spec.txt:994-1004
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "55"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-55 ===

=== AC thematic-ex-58 ===
Intent: A thematic break interrupts a paragraph with no blank lines needed (Thematic breaks example 58).
Suite: scoped
Cite: sources/spec.txt:1036-1044
Requires: executable=python3; scope=test
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Thematic breaks", "--number", "58"], capture_output=True, text=True, encoding="utf-8")
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC thematic-ex-58 ===

## User Acceptance

- None.

## Guardrails

- Do not special-case spec examples.
- Do not modify files under `sources/`.
- The breaks-over-list-items and breaks-over-setext rules are implemented through the shared predicate, not duplicated.
