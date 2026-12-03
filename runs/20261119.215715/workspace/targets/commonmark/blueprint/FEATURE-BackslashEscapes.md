---
drydock_blueprint_id: aa4dd378-905b-4db7-8b5e-e4f5dd625dc2
drydock_core_id: aa4dd378-905b-4db7-8b5e-e4f5dd625dc2
---
# FEATURE: Backslash Escapes

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Backslash escape helpers shared by the inline scanner, link parsing, and info strings. |
| Depends On  | FEATURE-Cli.md |
| Provides    | escape_processing |
| Phase       | 1 |

## Purpose

Provide `commonmark_core.escapes`. The helpers are tested directly here because rendering the full `Backslash escapes` section needs the inline parser. A later integration story runs those examples through the executable.

## Interface

- `escapes.unescape_backslashes(s: str) -> str`: a backslash followed by an ASCII punctuation character is replaced by that character. A backslash followed by anything else, or at the end of the string, stays literal. An escaped backslash consumes the following character's escaping, so `\\*` becomes `\*`.
- `escapes.is_escaped(text: str, pos: int) -> bool`: true iff `text[pos]` is ASCII punctuation and is immediately preceded by an odd-length run of backslashes.

ASCII punctuation is `!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~`.

## Behavior

- Escaped characters never act as markup.
- Escapes do not apply in code spans, code blocks, autolinks, or raw HTML. Those features do not call these helpers.
- A backslash at the end of a line is a hard break and is owned by FEATURE-HardBreaks.md.

## Programmatic Acceptance

=== AC escapes-punctuation ===
Intent: Every ASCII punctuation character preceded by a backslash unescapes to itself.

import string
from commonmark_core import escapes

bs = chr(92)
assert len(string.punctuation) == 32
for p in string.punctuation:
    src = bs + p
    assert escapes.unescape_backslashes(src) == p, p
=== END AC escapes-punctuation ===

=== AC escapes-non-punctuation ===
Intent: A backslash before a letter, digit, space, or tab stays a literal backslash, as does a trailing backslash.

import string
from commonmark_core import escapes

bs = chr(92)
for c in string.ascii_letters + string.digits + " " + chr(9):
    src = bs + c
    assert escapes.unescape_backslashes(src) == src, repr(c)
assert escapes.unescape_backslashes(bs) == bs
=== END AC escapes-non-punctuation ===

=== AC escapes-escaped-backslash ===
Intent: An escaped backslash yields one backslash and does not escape the next character.

from commonmark_core import escapes

bs = chr(92)
src = bs + bs + "*"
assert escapes.unescape_backslashes(src) == src[1:]
=== END AC escapes-escaped-backslash ===

=== AC escapes-embedded ===
Intent: Escapes are applied inside longer text and text without backslashes is unchanged.

from commonmark_core import escapes

bs = chr(92)
src = "foo" + bs + "*" + "bar"
assert escapes.unescape_backslashes(src) == src.replace(bs, "")
plain = "no escapes here"
assert escapes.unescape_backslashes(plain) == plain
=== END AC escapes-embedded ===

=== AC escapes-is-escaped ===
Intent: is_escaped reports escaped punctuation by counting the backslash run before a position.

from commonmark_core import escapes

bs = chr(92)
single = "a" + bs + "*" + "b"
assert escapes.is_escaped(single, 2) is True
assert escapes.is_escaped(single, 3) is False
double = bs + bs + "*"
assert escapes.is_escaped(double, 2) is False
assert escapes.is_escaped(double, 1) is True
letter = bs + "a"
assert escapes.is_escaped(letter, 1) is False
=== END AC escapes-is-escaped ===

## User Acceptance

- None.

## Guardrails

- No public Markdown implementation is used.
- This story does not implement the hard-break rule for a trailing backslash.
- The `Backslash escapes` section examples that need inline parsing are gated by the inline integration story. No case is dropped.
- Staged assets under `sources/` are never modified.
