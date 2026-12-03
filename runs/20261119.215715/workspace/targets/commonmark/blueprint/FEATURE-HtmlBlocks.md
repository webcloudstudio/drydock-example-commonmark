---
drydock_blueprint_id: b0e28424-cce3-4a6d-89c9-fcc2eebe77c1
drydock_core_id: b0e28424-cce3-4a6d-89c9-fcc2eebe77c1
---
# FEATURE: HTML Blocks

| Field | Value |
|-------|-------|
| Version | 20261119 V1 |
| Description | The seven kinds of HTML block, emitted raw and unescaped. |

## Purpose

Adds HTML blocks to the block parser (`commonmark_core.blocks`), following the CommonMark 0.31.2 "HTML blocks" section.

## Behavior

A block starts on a line that meets a start condition after up to three spaces of indentation. Four or more spaces means indented code, not an HTML block.

| Kind | Start condition | End condition |
|------|-----------------|---------------|
| 1 | line begins with `<pre`, `<script`, `<style` or `<textarea` (case-insensitive), followed by a space, tab, `>` or end of line | line contains `</pre>`, `</script>`, `</style>` or `</textarea>` (case-insensitive; need not match the start tag) |
| 2 | line begins with `<!--` | line contains `-->` |
| 3 | line begins with `<?` | line contains `?>` |
| 4 | line begins with `<!` followed by an ASCII letter | line contains `>` |
| 5 | line begins with `<![CDATA[` | line contains `]]>` |
| 6 | line begins with `<` or `</` followed by a block-level tag name from the spec list (case-insensitive), then a space, tab, end of line, `>` or `/>` | the next blank line |
| 7 | line is a complete open tag (any tag name except pre, script, style, textarea) or a complete closing tag, followed only by spaces and tabs to end of line | the next blank line |

- Kind 6 tag names: address, article, aside, base, basefont, blockquote, body, caption, center, col, colgroup, dd, details, dialog, dir, div, dl, dt, fieldset, figcaption, figure, footer, form, frame, frameset, h1-h6, head, header, hr, html, iframe, legend, li, link, main, menu, menuitem, nav, noframes, ol, optgroup, option, p, param, search, section, summary, table, tbody, td, tfoot, th, thead, title, tr, track, ul.
- The complete-tag test for kind 7 follows the spec's tag name, attribute, open tag and closing tag grammar. The tag must be complete on a single line.
- Kinds 1 through 6 may interrupt a paragraph. Kind 7 may not.
- If the first line also meets the end condition, the block is that one line only. For kinds 1 to 5 the end line is included whole, including any text after the end marker. Kinds 6 and 7 do not include the blank line.
- A block with no end line runs to the end of the document or the enclosing container.
- Lines are emitted raw and unescaped, with original indentation, joined by newlines. Constructs that look like start conditions inside a block are ignored.
- Inline-dependent and container-dependent examples are gated by `integration-block-sections`. Examples 148, 152, 155, 168-170, 176-179, 185, 186, 189, 190 and 193 are gated there, because they need emphasis, inline HTML, indented code, lists or block quotes.

## Programmatic Acceptance

=== AC html-ex149 ===
Intent: Example 149 of the HTML blocks section renders as the specification states; a type 6 block ends at a blank line.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2458-2477
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "149"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex149 ===

=== AC html-ex150 ===
Intent: Example 150 of the HTML blocks section renders as the specification states; an indented block runs to the end of the document.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2480-2488
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "150"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex150 ===

=== AC html-ex151 ===
Intent: Example 151 of the HTML blocks section renders as the specification states; a block may start with a closing tag.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2493-2499
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "151"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex151 ===

=== AC html-ex153 ===
Intent: Example 153 of the HTML blocks section renders as the specification states; a partial tag split at whitespace starts a block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2520-2528
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "153"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex153 ===

=== AC html-ex154 ===
Intent: Example 154 of the HTML blocks section renders as the specification states; a quoted attribute may span lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2531-2539
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "154"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex154 ===

=== AC html-ex156 ===
Intent: Example 156 of the HTML blocks section renders as the specification states; an incomplete tag still starts a block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2559-2565
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "156"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex156 ===

=== AC html-ex157 ===
Intent: Example 157 of the HTML blocks section renders as the specification states; a tag name followed by a line end starts a block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2568-2574
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "157"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex157 ===

=== AC html-ex158 ===
Intent: Example 158 of the HTML blocks section renders as the specification states; the start line need not be a valid tag.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2580-2586
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "158"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex158 ===

=== AC html-ex159 ===
Intent: Example 159 of the HTML blocks section renders as the specification states; a type 6 line can hold several tags.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2592-2596
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "159"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex159 ===

=== AC html-ex160 ===
Intent: Example 160 of the HTML blocks section renders as the specification states; a multi-line table block is passed through.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2599-2607
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "160"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex160 ===

=== AC html-ex161 ===
Intent: Example 161 of the HTML blocks section renders as the specification states; a fence inside a block is raw text.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2616-2626
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "161"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex161 ===

=== AC html-ex162 ===
Intent: Example 162 of the HTML blocks section renders as the specification states; a block quote marker inside a block is raw text.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2629-2635
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "162"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex162 ===

=== AC html-ex163 ===
Intent: Example 163 of the HTML blocks section renders as the specification states; a type 7 block starts with a complete tag alone on its line.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2642-2650
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "163"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex163 ===

=== AC html-ex164 ===
Intent: Example 164 of the HTML blocks section renders as the specification states; a type 7 tag name can be anything.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2655-2663
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "164"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex164 ===

=== AC html-ex165 ===
Intent: Example 165 of the HTML blocks section renders as the specification states; a type 7 open tag with attributes starts a block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2666-2674
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "165"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex165 ===

=== AC html-ex166 ===
Intent: Example 166 of the HTML blocks section renders as the specification states; a type 7 closing tag starts a block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2677-2683
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "166"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex166 ===

=== AC html-ex167 ===
Intent: Example 167 of the HTML blocks section renders as the specification states; a del tag on its own line gives a raw block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2692-2700
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "167"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex167 ===

=== AC html-ex171 ===
Intent: Example 171 of the HTML blocks section renders as the specification states; a type 1 pre block may contain blank lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2753-2769
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "171"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex171 ===

=== AC html-ex172 ===
Intent: Example 172 of the HTML blocks section renders as the specification states; a script block may contain blank lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2774-2788
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "172"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex172 ===

=== AC html-ex173 ===
Intent: Example 173 of the HTML blocks section renders as the specification states; a textarea block keeps Markdown text verbatim.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2793-2809
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "173"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex173 ===

=== AC html-ex174 ===
Intent: Example 174 of the HTML blocks section renders as the specification states; a style block with a multi-line start tag ends at the end tag.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2813-2829
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "174"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex174 ===

=== AC html-ex175 ===
Intent: Example 175 of the HTML blocks section renders as the specification states; a style block without an end tag runs to the document end.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2836-2846
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "175"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex175 ===

=== AC html-ex180 ===
Intent: Example 180 of the HTML blocks section renders as the specification states; text after the end tag stays in the block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2899-2907
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "180"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex180 ===

=== AC html-ex181 ===
Intent: Example 181 of the HTML blocks section renders as the specification states; a type 2 comment may contain blank lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2912-2924
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "181"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex181 ===

=== AC html-ex182 ===
Intent: Example 182 of the HTML blocks section renders as the specification states; a type 3 processing instruction ends at its terminator.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2930-2944
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "182"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex182 ===

=== AC html-ex183 ===
Intent: Example 183 of the HTML blocks section renders as the specification states; a type 4 declaration is a one-line block.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2949-2953
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "183"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex183 ===

=== AC html-ex184 ===
Intent: Example 184 of the HTML blocks section renders as the specification states; a type 5 CDATA block may contain blank lines.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2958-2986
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "184"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex184 ===

=== AC html-ex187 ===
Intent: Example 187 of the HTML blocks section renders as the specification states; a type 6 block interrupts a paragraph.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3017-3027
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "187"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex187 ===

=== AC html-ex188 ===
Intent: Example 188 of the HTML blocks section renders as the specification states; a type 6 block needs a blank line before Markdown resumes.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3034-3044
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "188"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex188 ===

=== AC html-ex191 ===
Intent: Example 191 of the HTML blocks section renders as the specification states; Markdown inside a block without blank lines stays raw.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3103-3111
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "191"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex191 ===

=== AC html-ex192 ===
Intent: Example 192 of the HTML blocks section renders as the specification states; nested table tags separated by blank lines pass through.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:3125-3145
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "HTML blocks", "--number", "192"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC html-ex192 ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt` or `sources/full_test.sh`.
- Never use a public Markdown implementation, including `html.parser`-based Markdown shortcuts.
- Never special-case spec examples; the seven start and end conditions are implemented generally.
- Raw HTML block content is never escaped or reflowed.
