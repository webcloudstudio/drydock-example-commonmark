---
drydock_blueprint_id: 196f0e9b-9163-4700-84cf-0b7d59103d07
drydock_core_id: 196f0e9b-9163-4700-84cf-0b7d59103d07
---
# ARCHITECTURE: commonmark

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Two-phase CommonMark 0.31.2 parser delivered as a Python package behind a `commonmark` launcher. |

## Purpose

`commonmark` reads UTF-8 Markdown on standard input and writes HTML on standard output. It is built
from the supplied specification only, with no public Markdown implementation, and follows the
spec appendix: phase 1 resolves block structure, phase 2 parses inlines.

## Foundation Contract

- source_root: `./` (application root)
- package: `commonmark_core`
- test_command: `pytest -q` (tests under `tests/`)
- environment: `.venv` created by `uv venv`; dependencies in `pyproject.toml` with committed `uv.lock`
- runtime dependencies: none (Python standard library only)
- entry point: `python3 -m commonmark_core`, reached through the root launcher `commonmark`
- the scoring assets in `sources/` are read-only and never modified

## Project Layout

```
commonmark                 POSIX shell launcher (executable, application root)
README.md                  stdin/stdout interface description
pyproject.toml, uv.lock
commonmark_core/
  __init__.py              markdown_to_html(text: str) -> str
  __main__.py              main(): stdin bytes -> stdout bytes
  preprocess.py            normalize_input(text), split_lines(text)
  blocks.py                parse_blocks(lines) -> Document (phase 1)
  inlines.py               parse_inlines(text, refmap) -> inline nodes (phase 2)
  render.py                render_html(document) -> str
  textutil.py              escape_html(s), encode_url(s)
tests/                     project pytest suite
sources/                   staged read-only conformance assets
```

## Pipeline

1. `__main__.main` reads all of stdin as bytes, decodes UTF-8 (undecodable bytes become U+FFFD so the exit status stays 0), and calls `markdown_to_html`.
2. `preprocess.normalize_input` replaces U+0000 with U+FFFD; `preprocess.split_lines` splits on LF, CR not followed by LF, or CRLF. No empty trailing line is produced for a final line ending.
3. Phase 1, `blocks.parse_blocks(lines)`: process lines sequentially against a tree of open blocks. For each line:
   1. walk open blocks from the document down the last-child chain; each block checks whether the line continues it (block quote needs `>`, list item needs indentation, paragraph needs a non-blank line). Unmatched blocks are not closed yet because the line may be a lazy continuation;
   2. after continuation markers are consumed, look for new block starts; when one is found, close the unmatched blocks, then create the new block under the last matched container;
   3. add the remaining text to the deepest open block (paragraph, code, heading, HTML).
   Setext headings form when a paragraph line is followed by an underline. Link reference definitions are detected when a paragraph closes; the accumulated lines are parsed for leading definitions into the reference map and any remainder stays a paragraph. The result is a `Document` block carrying `children` and `refmap`.
4. Phase 2, `inlines.parse_inlines`: walk the tree and parse paragraph and heading raw text into inline nodes using the reference map, using the spec's delimiter stack, look-for-link-or-image and process-emphasis algorithms.
5. `render.render_html` serializes the tree to HTML.

## Block Tree Contract

`Block` nodes expose `type` (string such as `document`, `paragraph`, `heading`, `thematic_break`, `block_quote`, `list`, `list_item`, `code_block`, `html_block`), `children` (list of `Block`), `parent`, `is_open`, `raw_text` (for leaf blocks that hold text), and type-specific attributes (heading `level`, list `tight`, and so on). `Document` additionally holds `refmap`. Later stories add block starts and continuation checks to the engine without restructuring its loop.

## Rendering Conventions

- Block elements are each followed by a newline; `<hr />`, `<br />` and `<img ... />` use the self-closing form.
- A soft line break renders as a newline; a hard line break renders as `<br />` plus a newline.
- Text is escaped for `&`, `<`, `>` and `"`.
- URLs are percent-encoded for characters outside the safe set, including non-ASCII and backslash, while existing `%XX` escapes are left alone.
- Output is compared after normalization by `sources/normalize.py`, so insignificant whitespace between block tags is not load-bearing.

## Module Ownership

| Boundary | Owning module | Allowed low-level access |
|---|---|---|
| Input normalization and line splitting | `commonmark_core.preprocess` | string operations only |
| Block structure and reference map | `commonmark_core.blocks` | `preprocess` output, `textutil` |
| Inline parsing | `commonmark_core.inlines` | `blocks` tree text, `textutil`, `html.entities` |
| HTML serialization | `commonmark_core.render` | `textutil` |
| Escaping and URL encoding | `commonmark_core.textutil` | `html`, `urllib.parse` |
| Process I/O (stdin, stdout, exit status) | `commonmark_core.__main__` | `sys.stdin.buffer`, `sys.stdout.buffer` |
| Persistence | none | no database |
| Configuration | none | no configuration or environment keys |
| File store | none | no files are read or written at runtime |
| External services | none | no network access |

## Technical Decisions

- Python standard library only; the HTML5 entity table comes from `html.entities.html5`.
- Until its owning story lands, each module exposes its entry function as a minimal pass-through that imports cleanly.
- The root `commonmark` launcher resolves its own directory, activates `.venv` when present, and runs `python3 -m commonmark_core`.
- Project tests are written beside the code; story acceptance covers only the slices a story owns.

## Programmatic Acceptance

=== AC foundation-module-contracts ===
Intent: Every package module imports cleanly and exposes its documented entry function, and the package-level converter maps empty input to empty output.
Requires: executable=python3; scope=test

import importlib
import os
import sys

sys.path.insert(0, os.getcwd())

contracts = {
    "preprocess": ["normalize_input", "split_lines"],
    "blocks": ["parse_blocks"],
    "inlines": ["parse_inlines"],
    "render": ["render_html"],
    "textutil": ["escape_html", "encode_url"],
}
for module_name, functions in contracts.items():
    module = importlib.import_module("commonmark_core." + module_name)
    for function in functions:
        assert callable(getattr(module, function)), (module_name, function)

package = importlib.import_module("commonmark_core")
assert callable(package.markdown_to_html)
empty = ""
assert package.markdown_to_html(empty) == empty
=== END AC foundation-module-contracts ===

=== AC foundation-textutil-roundtrip ===
Intent: HTML escaping and URL encoding are reversible by the standard inverse operations, so no input character is lost and special characters do not survive raw.
Requires: executable=python3; scope=test

import html
import os
import sys
import urllib.parse

sys.path.insert(0, os.getcwd())
from commonmark_core import textutil

bs = chr(92)
text = "a<b>&" + chr(34) + "c"
escaped = textutil.escape_html(text)
assert "<" not in escaped and ">" not in escaped
assert html.unescape(escaped) == text

url = "/a b" + bs + "c"
encoded = textutil.encode_url(url)
assert " " not in encoded and bs not in encoded
assert urllib.parse.unquote(encoded) == url
=== END AC foundation-textutil-roundtrip ===

## User Acceptance

- None.

## Guardrails

- Never use, import, or vendor a public Markdown implementation.
- No third-party runtime dependencies.
- Never modify `sources/full_test.sh`, `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, or `sources/spec.txt`.
- Never filter tests or special-case spec examples; behavior follows the specification's rules and appendix algorithms.
- The deliverable is the executable `commonmark` at the application root.
