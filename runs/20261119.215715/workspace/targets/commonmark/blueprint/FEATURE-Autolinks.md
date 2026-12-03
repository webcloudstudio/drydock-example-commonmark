---
drydock_blueprint_id: 24fcb2f4-af40-4191-83a3-7770d448e312
drydock_core_id: 24fcb2f4-af40-4191-83a3-7770d448e312
---
# FEATURE: Autolinks

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | URI and email autolinks written between angle brackets. |

## Purpose

Register an inline handler for `<` that recognizes URI autolinks and email autolinks per the
CommonMark 0.31.2 "Autolinks" section.

## Status

Planned. Phase 2.

## Trigger

The inline scanner meets `<` and the raw HTML handler (a separate story) has not claimed it. The
autolink check is attempted before the tag check where both could match, since the grammars do not overlap.

## Sequence

1. URI autolink: `<`, a scheme (2 to 32 characters: an ASCII letter followed by ASCII letters,
   digits, `+`, `.`, `-`), a colon, zero or more characters other than ASCII control characters,
   space, `<` and `>`, then `>`.
2. Email autolink: `<`, an address matching the HTML5 email regex given in the spec, then `>`.
3. The link text is the raw URI or address, HTML-escaped. Backslash escapes and entity references
   do not apply inside.
4. The href is the URI, or `mailto:` followed by the address for email. It is percent-encoded
   (backslash, backtick, brackets, non-ASCII and other unsafe characters become `%XX` from UTF-8)
   and HTML-escaped (`&` becomes `&amp;`) as the spec examples show.
5. If neither form matches, the `<` is left to other handlers or emitted as escaped text.

## Interface

- Handler logic for `<` registered via `register_handler`.
- Node kind `link` with destination, no title and a text child.
- A shared URL-normalization helper for percent-encoding, usable by the link stories.

## Routes

- None.

## Reads

- Subject text of the current leaf block.

## Writes

- A link inline node.

## Programmatic Acceptance

=== AC al-ex596 ===
Intent: A simple http URI autolink becomes a link whose text is the URI (spec example 596).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8805-8809

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "596"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex596 ===

=== AC al-ex597 ===
Intent: Ampersands in an autolink are escaped in both href and text (spec example 597).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8812-8816

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "597"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex597 ===

=== AC al-ex598 ===
Intent: An irc scheme autolink with a port is accepted (spec example 598).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8819-8823

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "598"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex598 ===

=== AC al-ex599 ===
Intent: An uppercase scheme is accepted and its case preserved (spec example 599).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8828-8832

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "599"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex599 ===

=== AC al-ex600 ===
Intent: A scheme containing plus signs is accepted (spec example 600).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8840-8844

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "600"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex600 ===

=== AC al-ex601 ===
Intent: A made-up scheme with a comma in the rest of the URI is accepted (spec example 601).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8847-8851

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "601"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex601 ===

=== AC al-ex602 ===
Intent: A URI with dots as its path is accepted (spec example 602).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8854-8858

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "602"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex602 ===

=== AC al-ex603 ===
Intent: A scheme followed by a host and port without slashes is accepted (spec example 603).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8861-8865

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "603"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex603 ===

=== AC al-ex604 ===
Intent: A URI containing a space is not an autolink (spec example 604).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8870-8874

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "604"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex604 ===

=== AC al-ex605 ===
Intent: Backslashes inside an autolink are literal and percent-encoded in the href (spec example 605).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8879-8883

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "605"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex605 ===

=== AC al-ex606 ===
Intent: An email autolink gets a mailto href (spec example 606).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8901-8905

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "606"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex606 ===

=== AC al-ex607 ===
Intent: An email address with a plus sign and mixed case is accepted (spec example 607).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8908-8912

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "607"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex607 ===

=== AC al-ex608 ===
Intent: Backslash escapes do not work inside email autolinks, so the angle brackets are plain text (spec example 608).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8917-8921

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "608"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex608 ===

=== AC al-ex609 ===
Intent: Empty angle brackets are not an autolink (spec example 609).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8926-8930

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "609"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex609 ===

=== AC al-ex610 ===
Intent: Spaces inside the brackets prevent an autolink (spec example 610).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8933-8937

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "610"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex610 ===

=== AC al-ex611 ===
Intent: A one-letter scheme is too short to be an autolink (spec example 611).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8940-8944

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "611"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex611 ===

=== AC al-ex612 ===
Intent: A bare dotted name without a scheme or at-sign is not an autolink (spec example 612).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8947-8951

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "612"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex612 ===

=== AC al-ex613 ===
Intent: A URL without angle brackets is not linked (spec example 613).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8954-8958

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "613"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex613 ===

=== AC al-ex614 ===
Intent: An email address without angle brackets is not linked (spec example 614).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:8961-8965

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Autolinks", "--number", "614"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC al-ex614 ===

## User Acceptance

- None.

## Guardrails

- Never use a public Markdown implementation.
- Backslash escapes and entity references are not processed inside autolinks.
- Do not special-case spec examples or edit the supplied runner assets under `sources/`.
