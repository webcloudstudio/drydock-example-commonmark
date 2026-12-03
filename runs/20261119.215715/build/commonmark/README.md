# commonmark

A CommonMark 0.31.2 parser executable that reads Markdown on standard input and writes HTML on standard output.

## Intent

This product is a CommonMark 0.31.2 parser delivered as a single executable named `commonmark` at the application root. It reads UTF-8 Markdown on standard input and writes HTML on standard output. It is built from the supplied specification, following its two-phase approach: block structure first, then inline parsing. Success means the supplied, unfiltered conformance suite passes completely.

## What It Does

Add ATX headings to the block engine.

Register an inline handler for `<` that recognizes URI autolinks and email autolinks per the
CommonMark 0.31.2 "Autolinks" section.

Provide `commonmark_core.escapes`. The helpers are tested directly here because rendering the full `Backslash escapes` section needs the inline parser. A later integration story runs those examples through the executable.

Adds block quotes as the first container block in `commonmark_core.blocks`, using the appendix "Phase 1" procedure that later list stories extend.

Block-level sections of the corpus contain examples that also need inline features built in later stories. This assembly story runs each such section in full against `./commonmark` and fixes any cross-feature defects it exposes. It adds no new capability.

Provide the single deliverable executable `commonmark` at the application root, plus input
normalization (`U+0000` replacement and line-ending splitting) and a concise README.

Register a handler for the backtick trigger in the inline scanner so that code spans are
recognized per the CommonMark 0.31.2 "Code spans" section.

Implement `*` and `_` emphasis and strong emphasis by following the Appendix "process emphasis"
procedure directly, and expose the delimiter stack for the link story.

Provide `commonmark_core.entities`. The helpers are tested directly here because rendering the full `Entity and numeric character references` section needs the inline parser. A later integration story runs those examples through the executable.

Adds fenced code blocks to the block parser (`commonmark_core.blocks`). The info string is processed through the backslash-escape and entity-decoding modules provided by `inl-002` and `inl-003`.

Renders hard line breaks as `<br />` followed by a newline, so `./commonmark` distinguishes hard from soft line breaks. Delivers `inline.hard_break`.

Adds HTML blocks to the block parser (`commonmark_core.blocks`), following the CommonMark 0.31.2 "HTML blocks" section.

Adds image handling to the shared look-for-link procedure so `./commonmark` renders inline, full, collapsed and shortcut images. Delivers `inline.image`.

Adds indented code blocks to the block parser (`commonmark_core.blocks`). The `commonmark` executable renders them for the CommonMark 0.31.2 "Indented code blocks" section.

Implements the `look_for_link` procedure from the specification appendix ("look for link or image") and the inline-link form `[text](dest "title")`, so the executable `./commonmark` renders `<a href title>` elements from inline links. Delivers capabilities `look_for_link` and `inline.inline_link`.

This is an assembly story. All block and inline capabilities now exist, so each corpus section that mixes in inline constructs runs complete with the supplied runner. Each section is its own criterion. Cross-feature defects they expose are fixed in the product, never in `sources/`.

The `Setext headings` section is included. Its examples that need emphasis, code spans, raw HTML or escapes could not run in the setext story, so this story is where they are first executed.

A direct check also confirms that every HTML5 named entity decodes to the value in the Python standard library table.

Provide `commonmark_core.inlines.parse_inlines(text, refmap)`, the second-phase entry point that
turns the raw content of one paragraph or heading into a list of inline nodes. It also provides
the renderer for those nodes. Later stories (code spans, autolinks, raw HTML, delimiter runs,
brackets, hard breaks) plug into the scanner through registered handlers.

Detects link reference definitions at the start of paragraphs, builds the reference map used later by reference links and images, and exposes `linkparse` helpers shared with inline link parsing. Depends on the escape and entity modules.

Add list items to the block parser (`commonmark_core.blocks`). Covers the spec section `List items` (rules 1-6, including sublists) except example 302, which needs setext headings and is gated by an integration story.

Complete the spec section `Lists`: list types, start numbers, blank-line handling between items, and tight/loose rendering. It also gates the `List items` examples that need loose-list detection.

Implement the line-by-line block engine in `commonmark_core.blocks`: a tree of open blocks, blank
lines closing blocks, and text appended to the last open paragraph. Render `<p>` elements with
escaped text.

Register inline handling of `<` for raw HTML tags per the CommonMark 0.31.2 "Raw HTML" section.

Extends the shared look-for-link procedure with the reference forms so `./commonmark` renders `[text][label]`, `[text][]` and `[text]` as links when a matching link reference definition exists. Delivers `inline.reference_link`.

A setext heading is one or more lines of paragraph text followed by an underline made of `=` characters (level 1) or `-` characters (level 2). This story adds the setext rule to the block parser from `commonmark_core.blocks`. It provides `block.setext_heading`.

Complete the spec section `Tabs`. Tabs are never expanded in output, but wherever indentation determines structure they act as spaces with tab stops of 4 columns.

Add the thematic break block start to the block engine.

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
uv sync
```

## Verification

```bash
python -m pytest
```

## Next Steps

- Complete the first-run checks above.
- Run `python -m pytest` before making release or deployment changes.
