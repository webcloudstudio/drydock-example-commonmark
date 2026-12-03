---
drydock_blueprint_id: 491ca4e4-c74e-42ee-91ab-5bcf417117fd
drydock_core_id: 491ca4e4-c74e-42ee-91ab-5bcf417117fd
---
# FEATURE: Images

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Image syntax `![alt](src "title")` and its reference forms, rendered as `<img>` with plain-text alt. |
| Phase       | 2 |

## Purpose

Adds image handling to the shared look-for-link procedure so `./commonmark` renders inline, full, collapsed and shortcut images. Delivers `inline.image`.

## Behavior

- `![` is pushed on the delimiter stack as an image opener.
- On `]`, the same look-for-link procedure resolves inline, full, collapsed and shortcut forms; a successful match produces an image node instead of a link.
- Building an image does not deactivate earlier `[` openers, and an image description may contain links.
- Rendering: `<img src="..." alt="..." title="..." />`. `alt` is the plain-string content of the description: emphasis and link formatting stripped, nested image and link text flattened to their text, code span content included. `src` is percent-encoded like link hrefs; `alt`, `src` and `title` are HTML-escaped. The `title` attribute is omitted when absent.
- An empty description produces `alt=""`.
- Link labels still cannot contain unescaped brackets, and `\!` or `!\[` produce a literal `!` or literal text as the escape rules dictate.

## Interfaces

- `inline.image`: image node production and its HTML rendering.

## Programmatic Acceptance

The complete `Images` section and the image examples inside `Links` (519, 522, 533) run in the inline integration story. This story gates a coverage set across all four forms.

=== AC inl008-ex574 ===
Intent: An inline image with a title renders as an img element with src, alt and title.
Suite: scoped
Cite: sources/spec.txt:8566-8570
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "574"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex574 ===

=== AC inl008-ex575 ===
Intent: A shortcut image takes its alt from the plain text of a description that contains emphasis, and its title from the definition.
Suite: scoped
Cite: sources/spec.txt:8573-8579
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "575"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex575 ===

=== AC inl008-ex576 ===
Intent: A nested image inside an image description contributes only its text to the outer alt.
Suite: scoped
Cite: sources/spec.txt:8582-8586
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "576"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex576 ===

=== AC inl008-ex577 ===
Intent: A link inside an image description is flattened to its text in the alt attribute.
Suite: scoped
Cite: sources/spec.txt:8589-8593
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "577"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex577 ===

=== AC inl008-ex578 ===
Intent: A collapsed reference image resolves from its own description text.
Suite: scoped
Cite: sources/spec.txt:8603-8609
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "578"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex578 ===

=== AC inl008-ex580 ===
Intent: A plain inline image without a title omits the title attribute.
Suite: scoped
Cite: sources/spec.txt:8621-8625
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "580"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex580 ===

=== AC inl008-ex583 ===
Intent: An image with an empty description produces an empty alt attribute.
Suite: scoped
Cite: sources/spec.txt:8642-8646
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "583"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex583 ===

=== AC inl008-ex586 ===
Intent: A collapsed reference image with a title renders the definition's source and title.
Suite: scoped
Cite: sources/spec.txt:8671-8677
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "586"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex586 ===

=== AC inl008-ex590 ===
Intent: A shortcut reference image resolves from a bare bracketed description.
Suite: scoped
Cite: sources/spec.txt:8716-8722
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "590"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex590 ===

=== AC inl008-ex595 ===
Intent: An escaped exclamation mark leaves a literal bang in front of an ordinary reference link.
Suite: scoped
Cite: sources/spec.txt:8772-8778
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Images$", "--number", "595"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl008-ex595 ===

## User Acceptance

- None.

## Guardrails

- Alt text is the plain-string content only; never render nested tags into `alt`.
- Images must not deactivate earlier `[` openers.
- Never edit the supplied read-only sources; never special-case spec examples; use no public Markdown implementation.
