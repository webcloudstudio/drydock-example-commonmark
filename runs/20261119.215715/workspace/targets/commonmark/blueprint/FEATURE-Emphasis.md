---
drydock_blueprint_id: 28836cb5-73aa-49de-93bf-2206516c40a9
drydock_core_id: 28836cb5-73aa-49de-93bf-2206516c40a9
---
# FEATURE: Emphasis

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Emphasis and strong emphasis via the spec appendix delimiter-stack algorithm. |

## Purpose

Implement `*` and `_` emphasis and strong emphasis by following the Appendix "process emphasis"
procedure directly, and expose the delimiter stack for the link story.

## Status

Planned. Phase 2.

## Trigger

The inline scanner meets a run of `*` or `_`, and later the end of the inline text.

## Sequence

1. On a delimiter run, emit a text node holding the run and push a delimiter stack entry on a
   doubly linked list. It records the text node, the character, the original count, the current
   count, and `can_open` and `can_close`.
2. Compute flanking using the characters before and after the run. Start and end of the text
   count as Unicode whitespace. Whitespace is the Unicode `Zs` category plus tab, line feed, form
   feed and carriage return. Punctuation is Unicode categories P and S (via `unicodedata`) plus the
   ASCII punctuation characters.
   - Left-flanking: not followed by whitespace, and either not followed by punctuation, or followed
     by punctuation and preceded by whitespace or punctuation.
   - Right-flanking: the mirror image.
   - For `*`: can_open is left-flanking; can_close is right-flanking.
   - For `_`: can_open is left-flanking and (not right-flanking or preceded by punctuation);
     can_close is right-flanking and (not left-flanking or followed by punctuation).
3. `process_emphasis(stack_bottom)` keeps `openers_bottom` per delimiter character, closer length
   modulo 3, and whether the closer can also open. It repeats: find the first potential closer
   after `stack_bottom`; look back for a valid opener of the same character that can open, above
   the relevant `openers_bottom`. If either the closer or opener can both open and close, the sum of
   the original lengths of the two runs must not be a multiple of 3 unless both lengths are
   multiples of 3.
4. If an opener is found: strong when both spans have at least 2 characters, otherwise emphasis.
   Insert the node after the opener text node; its children are the inlines between. Remove
   delimiters between opener and closer from the stack. Remove 1 or 2 characters from the opener
   and closer text nodes; delete nodes that become empty, and remove their stack entries. If
   the closer is removed, continue from the next stack element.
5. If none is found: set `openers_bottom` for this key to the element before the closer; if the
   closer cannot open, remove it from the stack; advance.
6. Run once at the end of the inline text with `stack_bottom` NULL, then remove all remaining
   delimiters. Leftover delimiter characters render as literal text.
7. Code spans, autolinks and raw HTML are consumed before any delimiter inside them is seen, so
   they bind more tightly than emphasis.

## Interface

- `DelimiterStack` (doubly linked list) with `push`, `remove` and `process_emphasis(stack_bottom)`,
  owned by the inline parser, so the link story can push `[` and `![` entries and call
  `process_emphasis` with a bracket as `stack_bottom`.
- Node kinds `emph` and `strong` with child lists.

## Routes

- None.

## Reads

- Subject characters adjacent to each delimiter run.

## Writes

- `emph` and `strong` nodes; delimiter text nodes are shortened or removed.

## Programmatic Acceptance

=== AC em-ex352 ===
Intent: Basic asterisk emphasis (spec example 352).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6330-6334

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "352"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex352 ===

=== AC em-ex353 ===
Intent: An opening asterisk followed by whitespace does not open emphasis (spec example 353).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6340-6344

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "353"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex353 ===

=== AC em-ex354 ===
Intent: An asterisk preceded by an alphanumeric and followed by punctuation is not left-flanking (spec example 354).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6351-6355

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "354"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex354 ===

=== AC em-ex355 ===
Intent: A Unicode non-breaking space counts as whitespace for flanking (spec example 355).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6360-6364

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "355"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex355 ===

=== AC em-ex356 ===
Intent: Unicode symbols count as punctuation for flanking (spec example 356).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6369-6382

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "356"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex356 ===

=== AC em-ex357 ===
Intent: Intraword emphasis with asterisks is permitted (spec example 357).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6387-6391

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "357"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex357 ===

=== AC em-ex358 ===
Intent: Intraword asterisk emphasis between digits (spec example 358).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6394-6398

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "358"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex358 ===

=== AC em-ex359 ===
Intent: Basic underscore emphasis (spec example 359).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6403-6407

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "359"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex359 ===

=== AC em-ex362 ===
Intent: Underscore emphasis is not allowed inside words (spec example 362).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6432-6436

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "362"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex362 ===

=== AC em-ex364 ===
Intent: Underscore intraword rule applies to non-ASCII letters (spec example 364).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6446-6450

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "364"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex364 ===

=== AC em-ex366 ===
Intent: An underscore that is both flanking but preceded by punctuation can open emphasis (spec example 366).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6467-6471

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "366"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex366 ===

=== AC em-ex371 ===
Intent: Nested emphasis with punctuation around the inner span (spec example 371).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6521-6525

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "371"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex371 ===

=== AC em-ex375 ===
Intent: Underscore emphasis nested within underscore emphasis (spec example 375).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6562-6566

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "375"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex375 ===

=== AC em-ex378 ===
Intent: Underscores inside an underscore-delimited span stay literal (spec example 378).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6585-6589

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "378"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex378 ===

=== AC em-ex380 ===
Intent: Basic strong emphasis with double asterisks (spec example 380).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6605-6609

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "380"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex380 ===

=== AC em-ex391 ===
Intent: Nested strong emphasis with double underscores around punctuation (spec example 391).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6704-6708

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "391"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex391 ===

=== AC em-ex404 ===
Intent: Strong emphasis with intraword double underscores inside the span (spec example 404).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6831-6835

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "404"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex404 ===

=== AC em-ex407 ===
Intent: Emphasis may span a line ending (spec example 407).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6861-6867

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "407"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex407 ===

=== AC em-ex411 ===
Intent: Emphasis nested directly within emphasis using the same delimiter (spec example 411).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6894-6898

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "411"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex411 ===

=== AC em-ex413 ===
Intent: Strong emphasis inside emphasis with no interior whitespace (spec example 413).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6907-6911

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "413"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex413 ===

=== AC em-ex414 ===
Intent: The multiple-of-3 rule prevents two consecutive emphasis sections (spec example 414).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6931-6935

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "414"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex414 ===

=== AC em-ex419 ===
Intent: Long delimiter runs with leftover literal asterisks outside the nesting (spec example 419).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6975-6979

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "419"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex419 ===

=== AC em-ex420 ===
Intent: Indefinite levels of mixed emphasis and strong emphasis nesting (spec example 420).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:6984-6988

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "420"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex420 ===

=== AC em-ex434 ===
Intent: Strong and emphasis nesting across a line ending (spec example 434).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7097-7103

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "434"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex434 ===

=== AC em-ex439 ===
Intent: An escaped asterisk inside emphasis is allowed at the span edge (spec example 439).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7139-7143

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "439"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex439 ===

=== AC em-ex444 ===
Intent: Unmatched excess opening asterisks appear outside the emphasis (spec example 444).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7178-7182

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "444"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex444 ===

=== AC em-ex447 ===
Intent: Four opening asterisks and one closer leave three literal asterisks outside (spec example 447).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7199-7203

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "447"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex447 ===

=== AC em-ex456 ===
Intent: Unmatched excess underscores appear outside the emphasis (spec example 456).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7265-7269

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "456"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex456 ===

=== AC em-ex458 ===
Intent: Three opening underscores and a double closer leave one literal underscore (spec example 458).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7283-7287

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "458"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex458 ===

=== AC em-ex463 ===
Intent: Emphasis directly inside emphasis requires different delimiters (spec example 463).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7321-7325

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "463"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex463 ===

=== AC em-ex469 ===
Intent: Triple asterisks produce emphasis wrapping strong emphasis (spec example 469).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7372-7376

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "469"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex469 ===

=== AC em-ex471 ===
Intent: When two spans overlap, the first takes precedence (spec example 471).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7388-7392

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "471"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex471 ===

=== AC em-ex472 ===
Intent: Overlapping strong and emphasis spans resolve to the first one (spec example 472).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7395-7399

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "472"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex472 ===

=== AC em-ex473 ===
Intent: With two spans sharing a closer, the shorter one that opens later wins (spec example 473).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7404-7408

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "473"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex473 ===

=== AC em-ex477 ===
Intent: Raw HTML binds more tightly than emphasis, so an asterisk in an attribute value is not a delimiter (spec example 477).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7434-7438

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "477"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex477 ===

=== AC em-ex480 ===
Intent: A code span binds more tightly than emphasis, so an asterisk inside it is not a delimiter (spec example 480).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7455-7459

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "480"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex480 ===

=== AC em-ex482 ===
Intent: An autolink binds more tightly than emphasis, so asterisks inside its URI are not delimiters (spec example 482).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:7469-7473

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Emphasis and strong emphasis", "--number", "482"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC em-ex482 ===

## User Acceptance

- None.

## Guardrails

- Never use a public Markdown implementation.
- Follow the Appendix "process emphasis" algorithm directly; do not substitute a regex-based approach.
- Do not special-case spec examples or edit the supplied runner assets under `sources/`.
- Do not require link or image capabilities in this story; examples that contain links are gated by the later integration story.
