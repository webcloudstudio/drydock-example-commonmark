---
drydock_blueprint_id: 57028d5a-f286-40d5-ba1e-f88096e708a7
drydock_core_id: 57028d5a-f286-40d5-ba1e-f88096e708a7
---
# FEATURE: Tabs

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Tab stops of 4 columns wherever indentation defines block structure. |
| Depends On  | FEATURE-BlockQuotes.md, FEATURE-ListItems.md, FEATURE-Lists.md, FEATURE-ThematicBreaks.md, FEATURE-AtxHeadings.md, FEATURE-IndentedCode.md |
| Provides    | tab_handling |
| Phase       | 1 |

## Purpose

Complete the spec section `Tabs`. Tabs are never expanded in output, but wherever indentation determines structure they act as spaces with tab stops of 4 columns.

## Behavior

- The block parser tracks column positions, not only character offsets, through container markers.
- A tab after `>` or after a list marker is partially consumed. The columns not used by the marker's optional space become indentation of the content. For example, `>` followed by two tabs gives an indented code block with two leading spaces.
- Indented code accepts a tab as four columns of indentation. Interior tabs in code are output literally.
- A tab after the ATX `#` run is a valid separator. Tabs between thematic-break characters are allowed.
- Continuation paragraphs in list items may be indented with a tab.

## Programmatic Acceptance

=== AC tabs-section ===
Intent: Every example in the Tabs section (tab-based indentation in code, lists, block quotes, headings and thematic breaks) renders as specified.
Suite: scoped
Probe: --dump-tests
Probe Count: json

import os
import subprocess

result = subprocess.run(["python3", "sources/spec_tests.py", "--program", os.path.abspath("commonmark"), "--spec", "sources/spec.txt", "--pattern", "^Tabs$"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC tabs-section ===

## User Acceptance

- None.

## Guardrails

- Tabs are never expanded to spaces in output text.
- No public Markdown implementation is used.
- Staged assets under `sources/` are never modified.
- Spec examples are never special-cased.
