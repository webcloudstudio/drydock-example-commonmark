---
drydock_blueprint_id: ccd4ee22-d097-42fb-af06-7d6cf095ecf6
drydock_core_id: ccd4ee22-d097-42fb-af06-7d6cf095ecf6
---
# FEATURE: Inline Text

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Inline parser framework: left-to-right scanner, literal text, escapes and entities, soft line breaks, and HTML text escaping. |

## Purpose

Provide `commonmark_core.inlines.parse_inlines(text, refmap)`, the second-phase entry point that
turns the raw content of one paragraph or heading into a list of inline nodes. It also provides
the renderer for those nodes. Later stories (code spans, autolinks, raw HTML, delimiter runs,
brackets, hard breaks) plug into the scanner through registered handlers.

## Status

Planned. Phase 2 (inline parsing).

## Trigger

The block renderer calls `parse_inlines` for the raw content of every paragraph and every ATX or
setext heading. No other block type receives inline parsing. Block structure always takes
precedence over inline structure: the scanner only ever sees the raw content of one leaf block.

## Sequence

1. The block phase supplies the raw content string (already stripped of leading and trailing
   spaces and tabs) and the reference map built in phase 1.
2. `InlineParser` holds `subject`, `pos`, `refmap`, and the node list. It scans left to right.
3. A character-class table maps each special trigger character to a registered handler. The
   triggers are line feed, backslash, backtick, `&`, `<`, `*`, `_`, `[`, `]` and `!`. Stories after
   this one register handlers via `register_handler(char, fn)`. A handler returns whether it
   consumed input; if not, the character becomes literal text.
4. Any run of characters that are not triggers becomes a single text node.
5. This story implements the handlers for backslash escapes, entity and numeric references (using
   the escape_processing and entity_decoding modules from the stories that provide them), and line
   endings. Until a later story registers a handler, its trigger character is emitted as literal text.
6. A line ending becomes a soft break node. Spaces and tabs at the end of the line before the
   line ending, and leading spaces on the following line, are removed.
7. Rendering escapes `&`, `<`, `>` and `"` in text nodes. A soft break renders as a newline.

## Interface

- `parse_inlines(text: str, refmap) -> list[Node]`
- `render_inlines(nodes) -> str`
- `register_handler(char: str, fn)` for later stories.
- Node kinds in this story: text and softbreak. Later stories add code, html, emph, strong, link,
  image and hardbreak.

## Routes

- None.

## Reads

- Raw leaf-block content and the reference map.

## Writes

- Standard output only, through the existing renderer.

## Programmatic Acceptance

=== AC inl001-ex651 ===
Intent: A plain line ending inside a paragraph is kept as a line ending (spec example 651).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9402-9408

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Soft line breaks", "--number", "651"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl001-ex651 ===

=== AC inl001-ex652 ===
Intent: Spaces at the end of a line and at the start of the next line are removed around a soft break (spec example 652).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9414-9420

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Soft line breaks", "--number", "652"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl001-ex652 ===

=== AC inl001-ex653 ===
Intent: Ordinary punctuation without markdown meaning is passed through as text (spec example 653).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9434-9438

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Textual content", "--number", "653"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl001-ex653 ===

=== AC inl001-ex654 ===
Intent: Non-ASCII text is preserved in paragraph output (spec example 654).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9441-9445

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Textual content", "--number", "654"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl001-ex654 ===

=== AC inl001-ex655 ===
Intent: Internal runs of spaces inside a line are preserved verbatim (spec example 655).
Suite: scoped
Probe: --dump-tests
Probe Count: json
Cite: sources/spec.txt:9450-9454

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "sources/spec_tests.py", "--program", "./commonmark", "--spec", "sources/spec.txt", "--pattern", "Textual content", "--number", "655"],
    capture_output=True, text=True,
)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC inl001-ex655 ===

## User Acceptance

- None.

## Guardrails

- Never use a public Markdown implementation.
- Do not special-case spec examples or edit the supplied runner assets under `sources/`.
- Inline parsing only receives the raw content of a single leaf block; it never alters block structure.
- Text nodes are HTML-escaped on output; no raw input reaches output except through the raw HTML story.
