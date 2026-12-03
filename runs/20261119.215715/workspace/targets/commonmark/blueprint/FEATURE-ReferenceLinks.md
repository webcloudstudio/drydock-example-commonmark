---
drydock_blueprint_id: 6332a537-af30-4fd8-a359-bcb20e4cda58
drydock_core_id: 6332a537-af30-4fd8-a359-bcb20e4cda58
---
# FEATURE: Reference Links

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Full, collapsed and shortcut reference links resolved against the link reference map. |
| Phase       | 2 |

## Purpose

Extends the shared look-for-link procedure with the reference forms so `./commonmark` renders `[text][label]`, `[text][]` and `[text]` as links when a matching link reference definition exists. Delivers `inline.reference_link`.

## Behavior

- After the inline form fails for an active `[` opener, try, in order:
  1. Full reference: `]` immediately followed by a link label `[label]` (no whitespace between).
  2. Collapsed reference: `]` immediately followed by `[]`; the link text itself is the label.
  3. Shortcut reference: no following label; the link text is the label.
- A link label starts with `[`, ends at the first unescaped `]`, has at least one non-whitespace character, at most 999 characters, and no unescaped brackets inside.
- Matching uses the normalized label: strip brackets, Unicode case fold, trim, collapse internal runs of spaces, tabs and line endings to one space. Matching is on raw label text, never on parsed inlines. The first definition in document order wins (the reference map keeps first definitions).
- A full reference whose label is not defined is not a link; the shortcut form for the first bracket pair is not tried when a label (`[bar]`) follows, per the spec examples; the second bracket pair may itself be a shortcut link.
- Link text rules equal the inline-link rules, including that links never nest.
- Inline links take precedence over reference interpretations.
- The reference map and `linkparse` are supplied by the link reference definitions story.

## Interfaces

- `inline.reference_link`: link node production for full, collapsed and shortcut forms.

## Programmatic Acceptance

The complete `Links` section is run by the inline integration story. This story gates the reference-link examples that require only capabilities declared before it (the image-containing example 533 is gated later).

=== AC inl007-ex529 ===
Intent: A full reference link resolves its label against a definition and takes the definition's destination and title.
Suite: scoped
Cite: sources/spec.txt:8014-8020
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "529"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex529 ===

=== AC inl007-ex541 ===
Intent: Label matching is case-insensitive for full references.
Suite: scoped
Cite: sources/spec.txt:8143-8149
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "541"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex541 ===

=== AC inl007-ex543 ===
Intent: Consecutive internal whitespace and line endings in labels collapse to a single space for matching.
Suite: scoped
Cite: sources/spec.txt:8166-8173
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "543"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex543 ===

=== AC inl007-ex544 ===
Intent: A space between the link text and the link label prevents a full reference, leaving the first bracket pair literal.
Suite: scoped
Cite: sources/spec.txt:8179-8185
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "544"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex544 ===

=== AC inl007-ex545 ===
Intent: A line ending between the link text and the link label also prevents a full reference.
Suite: scoped
Cite: sources/spec.txt:8188-8196
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "545"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex545 ===

=== AC inl007-ex555 ===
Intent: A collapsed reference link uses its own text as the label.
Suite: scoped
Cite: sources/spec.txt:8342-8348
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "555"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex555 ===

=== AC inl007-ex559 ===
Intent: A shortcut reference link resolves from a bare bracketed label.
Suite: scoped
Cite: sources/spec.txt:8395-8401
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "559"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex559 ===

=== AC inl007-ex567 ===
Intent: A full reference takes precedence over a shortcut reference when both labels are defined.
Suite: scoped
Cite: sources/spec.txt:8480-8487
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "567"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex567 ===

=== AC inl007-ex570 ===
Intent: An inline link takes precedence over a reference definition; text that is not a valid inline form falls back to the shortcut reference.
Suite: scoped
Cite: sources/spec.txt:8507-8513
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "570"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex570 ===

=== AC inl007-ex571 ===
Intent: In a chain of bracket pairs, the second pair resolves as a reference and the first stays literal text.
Suite: scoped
Cite: sources/spec.txt:8518-8524
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "571"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex571 ===

=== AC inl007-ex572 ===
Intent: When both the first and last bracket pairs are defined, the first resolves as a full reference and the last as a shortcut.
Suite: scoped
Cite: sources/spec.txt:8530-8537
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "572"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex572 ===

=== AC inl007-ex573 ===
Intent: A shortcut is not formed when a label follows, even if that following label is undefined.
Suite: scoped
Cite: sources/spec.txt:8543-8550
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Links$", "--number", "573"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl007-ex573 ===

## User Acceptance

- None.

## Guardrails

- Match labels on normalized raw text, never on parsed inlines.
- The first definition for a label wins.
- Never edit the supplied read-only sources; never special-case spec examples; use no public Markdown implementation.
EOF_PLACEHOLDER_REMOVED
