---
drydock_blueprint_id: 75d09723-751a-4f89-acb4-b8a9256110bf
drydock_core_id: 75d09723-751a-4f89-acb4-b8a9256110bf
---
# FEATURE: Block Sections Integration

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Integration gate running complete block-level corpus sections once all block and inline capabilities exist. |
| Phase       | 3 |

## Purpose

Block-level sections of the corpus contain examples that also need inline features built in later stories. This assembly story runs each such section in full against `./commonmark` and fixes any cross-feature defects it exposes. It adds no new capability.

## Behavior

- Each section below is run complete through `sources/spec_tests.py` with an anchored section selector.
- Defects revealed are fixed in the product code; `sources/` is never edited.

## Programmatic Acceptance

Sections gated here: Tabs, ATX headings, Paragraphs, Blank lines, Block quotes, Lists, HTML blocks.

=== AC block-tabs ===
Intent: Every example in the Tabs section renders correctly, including tabs in code blocks, block quotes, list items and headings.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Tabs$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-tabs ===

=== AC block-atx ===
Intent: Every example in the ATX headings section renders correctly, including inline content in headings and closing sequences.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^ATX headings$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-atx ===

=== AC block-paragraphs ===
Intent: Every example in the Paragraphs section renders correctly, including indentation and hard breaks inside paragraphs.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Paragraphs$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-paragraphs ===

=== AC block-blank-lines ===
Intent: Every example in the Blank lines section renders correctly, including leading and trailing blank lines being ignored.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Blank lines$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-blank-lines ===

=== AC block-quotes ===
Intent: Every example in the Block quotes section renders correctly, including lazy continuation and nesting.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Block quotes$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-quotes ===

=== AC block-lists ===
Intent: Every example in the Lists section renders correctly, including list types, start numbers and tight versus loose rendering.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Lists$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-lists ===

=== AC block-html-blocks ===
Intent: Every example in the HTML blocks section renders correctly across all seven start and end condition kinds, including inline content after blocks end.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^HTML blocks$"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC block-html-blocks ===

## User Acceptance

- None.

## Guardrails

- Do not edit anything under `sources/`; fix defects in the product code only.
- Do not filter or special-case spec examples.
- Each selector must be anchored to a heading that owns examples.
