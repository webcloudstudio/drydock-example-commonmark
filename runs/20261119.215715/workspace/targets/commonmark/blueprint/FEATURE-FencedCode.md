---
drydock_blueprint_id: e00179d7-d6c4-46cd-905e-8e3ac742d719
drydock_core_id: e00179d7-d6c4-46cd-905e-8e3ac742d719
---
# FEATURE: Fenced Code

| Field | Value |
|-------|-------|
| Version | 20261119 V1 |
| Description | Fenced code blocks with backtick or tilde fences, info strings and language classes. |

## Purpose

Adds fenced code blocks to the block parser (`commonmark_core.blocks`). The info string is processed through the backslash-escape and entity-decoding modules provided by `inl-002` and `inl-003`.

## Behavior

- An opening fence is three or more consecutive backticks or tildes, preceded by up to three spaces of indentation. Backticks and tildes cannot be mixed.
- The rest of the opening line is the info string, trimmed of leading and trailing spaces and tabs. For a backtick fence the info string must not contain a backtick. Otherwise the line is not a fence and is parsed as a paragraph with inlines.
- The info string has backslash escapes and entity references processed. Its first word, when nonempty, is rendered as `class="language-WORD"` on the `<code>` element.
- A closing fence uses the same character as the opening fence and is at least as long. It has up to three spaces of indentation and only spaces or tabs after it. It never has an info string. Four or more spaces of indentation means it is content.
- If the opening fence is indented N spaces (up to 3), up to N spaces of leading indentation are removed from each content line. Lines indented N spaces or fewer lose all of their indentation. Unindented lines are unchanged.
- An unclosed fence runs to the end of the document or the enclosing container.
- A fenced block can interrupt a paragraph and needs no blank line before or after.
- Content is literal, so it is not parsed as inlines. It is HTML-escaped. An empty block renders as `<pre><code></code></pre>`.
- Interactions are gated by later integration stories, not here. These include code-span and info-string interplay, block quote and list containers, and setext headings. Examples 121, 128, 138, 141, 145 are gated by `integration-block-sections`.

## Programmatic Acceptance

=== AC fenced-ex119 ===
Intent: Example 119 of the Fenced code blocks section renders as the specification states.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1980-1989
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "119"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex119 ===

=== AC fenced-ex120 ===
Intent: Example 120 of the Fenced code blocks section renders as the specification states; tilde fences work.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:1994-2003
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "120"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex120 ===

=== AC fenced-ex122 ===
Intent: Example 122 of the Fenced code blocks section renders as the specification states; a different fence character does not close.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2018-2027
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "122"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex122 ===

=== AC fenced-ex123 ===
Intent: Example 123 of the Fenced code blocks section renders as the specification states; backticks do not close a tilde fence.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2030-2039
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "123"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex123 ===

=== AC fenced-ex124 ===
Intent: Example 124 of the Fenced code blocks section renders as the specification states; the closing fence must be at least as long.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2044-2053
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "124"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex124 ===

=== AC fenced-ex125 ===
Intent: Example 125 of the Fenced code blocks section renders as the specification states; a shorter tilde fence does not close.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2056-2065
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "125"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex125 ===

=== AC fenced-ex126 ===
Intent: Example 126 of the Fenced code blocks section renders as the specification states; an unclosed empty fence ends at the document end.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2071-2075
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "126"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex126 ===

=== AC fenced-ex127 ===
Intent: Example 127 of the Fenced code blocks section renders as the specification states; a shorter fence inside an unclosed block is content.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2078-2088
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "127"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex127 ===

=== AC fenced-ex129 ===
Intent: Example 129 of the Fenced code blocks section renders as the specification states; blank lines alone are valid content.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2107-2116
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "129"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex129 ===

=== AC fenced-ex130 ===
Intent: Example 130 of the Fenced code blocks section renders as the specification states; an empty closed block is allowed.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2121-2126
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "130"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex130 ===

=== AC fenced-ex131 ===
Intent: Example 131 of the Fenced code blocks section renders as the specification states; one space of fence indentation is removed.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2133-2142
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "131"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex131 ===

=== AC fenced-ex132 ===
Intent: Example 132 of the Fenced code blocks section renders as the specification states; two spaces of fence indentation are removed.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2145-2156
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "132"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex132 ===

=== AC fenced-ex133 ===
Intent: Example 133 of the Fenced code blocks section renders as the specification states; at most the fence indentation is removed.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2159-2170
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "133"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex133 ===

=== AC fenced-ex134 ===
Intent: Example 134 of the Fenced code blocks section renders as the specification states; four spaces of indentation make indented code.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2175-2184
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "134"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex134 ===

=== AC fenced-ex135 ===
Intent: Example 135 of the Fenced code blocks section renders as the specification states; a closing fence may be indented.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2190-2197
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "135"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex135 ===

=== AC fenced-ex136 ===
Intent: Example 136 of the Fenced code blocks section renders as the specification states; closing indentation need not match opening.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2200-2207
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "136"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex136 ===

=== AC fenced-ex137 ===
Intent: Example 137 of the Fenced code blocks section renders as the specification states; a closing fence indented four spaces is content.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2212-2220
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "137"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex137 ===

=== AC fenced-ex139 ===
Intent: Example 139 of the Fenced code blocks section renders as the specification states; a closing fence has no internal spaces.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2235-2243
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "139"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex139 ===

=== AC fenced-ex140 ===
Intent: Example 140 of the Fenced code blocks section renders as the specification states; fences interrupt and precede paragraphs.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2249-2260
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "140"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex140 ===

=== AC fenced-ex142 ===
Intent: Example 142 of the Fenced code blocks section renders as the specification states; the language class is emitted.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2288-2299
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "142"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex142 ===

=== AC fenced-ex143 ===
Intent: Example 143 of the Fenced code blocks section renders as the specification states; only the first info word becomes the class.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2302-2313
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "143"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex143 ===

=== AC fenced-ex144 ===
Intent: Example 144 of the Fenced code blocks section renders as the specification states; an unusual info string still yields a class.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2316-2321
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "144"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex144 ===

=== AC fenced-ex146 ===
Intent: Example 146 of the Fenced code blocks section renders as the specification states; tilde info strings may contain backticks.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2337-2344
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "146"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex146 ===

=== AC fenced-ex147 ===
Intent: Example 147 of the Fenced code blocks section renders as the specification states; a closing fence cannot carry an info string.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:2349-2356
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Fenced code blocks", "--number", "147"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-ex147 ===

=== AC fenced-escape-info-ex24 ===
Intent: Example 24 of the Backslash escapes section renders as the specification states; a backslash escape in an info string is applied.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:613-620
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Backslash escapes", "--number", "24"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-escape-info-ex24 ===

=== AC fenced-entity-info-ex34 ===
Intent: Example 34 of the Entity and numeric character references section renders as the specification states; an entity in an info string is decoded.
Suite: scoped
Requires: executable=python3; scope=test
Cite: sources/spec.txt:751-758
Probe: --dump-tests
Probe Count: json

import os
import subprocess
import sys

r = subprocess.run([sys.executable, "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "Entity and numeric character references", "--number", "34"], capture_output=True, text=True)
print(r.stdout)
print(r.stderr, file=sys.stderr)
assert r.returncode == 0
=== END AC fenced-entity-info-ex34 ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, `sources/spec.txt` or `sources/full_test.sh`.
- Never use a public Markdown implementation.
- Never special-case spec examples; the rules are implemented generally.
- Fenced content is never parsed as inlines and never has entities or escapes processed.
