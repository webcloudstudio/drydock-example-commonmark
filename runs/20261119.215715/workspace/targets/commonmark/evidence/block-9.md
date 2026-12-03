# Evidence: Block 9 · Service (block-9)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 6988
- execution id: 20261119.230343.066Z-94dffd7b

## Stories built
- Inline parser framework: text, soft line breaks, and block-over-inline precedence. (inl-001) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-InlineText.md (SP 2313)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/inlines.py
- commonmark_core/render.py
- tests/test_inlines.py
- tests/test_package_contracts.py
- tests/test_render_paragraphs.py

## Pre-build acceptance observation
- GREEN (prepassed): 562cbbfe-ab1a-581b-8bc6-80dbae58bd35 (FEATURE-InlineText.md)
  intent: A plain line ending inside a paragraph is kept as a line ending (spec example 651).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 34fff605-dba7-5f4f-b68e-1829c76000f3 (FEATURE-InlineText.md)
  intent: Spaces at the end of a line and at the start of the next line are removed around a soft break (spec example 652).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): b8009821-6966-59db-9a5b-7134ab59a079 (FEATURE-InlineText.md)
  intent: Ordinary punctuation without markdown meaning is passed through as text (spec example 653).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 3975b604-8fcf-51a7-9de0-68ad4d54ae49 (FEATURE-InlineText.md)
  intent: Non-ASCII text is preserved in paragraph output (spec example 654).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 45e7450b-df46-5574-8b95-37f0be9e85eb (FEATURE-InlineText.md)
  intent: Internal runs of spaces inside a line are preserved verbatim (spec example 655).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: 562cbbfe-ab1a-581b-8bc6-80dbae58bd35 (FEATURE-InlineText.md)
  intent: A plain line ending inside a paragraph is kept as a line ending (spec example 651).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 34fff605-dba7-5f4f-b68e-1829c76000f3 (FEATURE-InlineText.md)
  intent: Spaces at the end of a line and at the start of the next line are removed around a soft break (spec example 652).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b8009821-6966-59db-9a5b-7134ab59a079 (FEATURE-InlineText.md)
  intent: Ordinary punctuation without markdown meaning is passed through as text (spec example 653).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3975b604-8fcf-51a7-9de0-68ad4d54ae49 (FEATURE-InlineText.md)
  intent: Non-ASCII text is preserved in paragraph output (spec example 654).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 45e7450b-df46-5574-8b95-37f0be9e85eb (FEATURE-InlineText.md)
  intent: Internal runs of spaces inside a line are preserved verbatim (spec example 655).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application files.The inline module is a pass-through stub, and the renderer escapes raw paragraph and heading text. Next I'll check the existing tests, the spec examples, and the test baseline.The spec adds backslash escapes and entity decoding in this step, and it routes paragraph and heading text through the scanner. That will change two existing tests that pin the old pass-through behavior, so I'll note those. First, a baseline run of the test suite and the four scoped acceptance checks.Baseline is 688 passing tests, and the four scoped acceptance probes already pass on the pass-through stub. Next I'll replace the stub with the scanner: a trigger table, a handler registry, text merging, escapes, entities, and soft breaks.Next I'll wire the scanner into the renderer for paragraphs and headings. The renderer finds the reference map by walking up to the document root.I'll run the full test suite and the four scoped acceptance checks against the new code.Both failures are stub-era tests that pin the pass-through behavior this step is required to replace. Neither is a declared acceptance assertion, so I'll update them to the new behavior rather than leave them red.Now the new test module. It covers the scanner's public surface, the escape and entity handlers, soft breaks, literal triggers, handler registration, and block-over-inline precedence. Each test compares a returned value against an expected value.One of those tests hand-types a multi-code-point character. I'll derive its expected value from the standard table instead, then run the suite.All 89 new inline tests pass. The file-changed notice is from my own `sed` import fix, so the content is as intended. Next I'll run the full suite, re-run the acceptance checks with their true exit codes, and confirm `sources/` is untouched.One failure remains: `Inline` is declared `eq=False`, so the contract test's equality check compares object identity. I'll compare the node's fields instead, which is what the test is meant to check.Inline parsing for block 9 is in place. The five scoped acceptance checks pass and the full pytest suite is green at 777 tests.

**What changed**
- `commonmark_core/inlines.py`: the pass-through stub is now a left-to-right scanner. It has a trigger table, a handler registry (`register_handler`), text runs, backslash escapes, entity and numeric references, and soft breaks. Spaces before a line ending and leading spaces after it are removed. `render_inlines` escapes text and renders a soft break as a newline.
- `commonmark_core/render.py`: paragraphs and headings now go through `parse_inlines` and `render_inlines`. The reference map comes from the document root.
- `tests/test_inlines.py` (new, 89 tests): the scanner, escapes, entities, soft breaks, literal triggers, handler registration, rendering, and block-over-inline precedence through `markdown_to_html`.

**Existing tests I changed**
Two stub-era tests asserted pass-through behavior that this step is required to replace. Neither is a declared acceptance assertion.
- `test_render_paragraphs.py`: `a\*b` now expects `<p>a*b</p>`, not the old backslash-preserving output.
- `test_package_contracts.py`: `parse_inlines("text", {})` now expects one text node, not `[]`.

**Verification**
- `uv run pytest -q`: 777 passed, 0 failed. The baseline before my changes was 688.
- Scoped acceptance checks, spec examples 651 to 655, each run through `spec_tests.py` with its real exit code: all exit 0.
- `sources/` is untouched. I did not run `full_test.sh` because this story is scoped.
- Nothing was committed.

**Choices I made where the spec was silent**
- Adjacent text pieces from escapes and entities merge into one text node, so `a\*b` is a single node `a*b`.
- `register_handler` raises `ValueError` for any character that is not in the trigger table.
- Trailing spaces before a line ending are all removed for now. The two-space hard break belongs to a later story.
- A backslash before a line ending stays a literal backslash until the hard-break story claims it.
- `Node` is an alias for the existing `Inline` class, to match the spec's naming.

<blueprint-decisions>
[{"spec":"FEATURE-InlineText.md","severity":"Low","subject":"Adjacent text merging","decision":"Text produced by escapes, entities and plain runs is merged into one text node. The spec only says a non-trigger run is one node, so I merged everything adjacent. Acceptable, or should escape and entity output stay as separate nodes?"},{"spec":"FEATURE-InlineText.md","severity":"Low","subject":"Trigger registration validation","decision":"register_handler rejects characters outside the trigger table with ValueError. The spec does not say what happens for other characters. Acceptable?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/inlines.py
- commonmark_core/render.py
- tests/test_inlines.py
- tests/test_package_contracts.py
- tests/test_render_paragraphs.py

SUMMARY:
Implemented the inline scanner for paragraph and heading text: trigger table and handler registry, literal text runs, backslash escapes, entity and numeric references, soft line breaks with surrounding space removal, and HTML escaping of text. Wired paragraph and heading rendering through `parse_inlines` and `render_inlines`. Checks run: `uv run --frozen pytest -q` gave 777 passed, 0 failed. The scoped spec checks for examples 651 to 655 each exited 0. `sources/` is unmodified. `full_test.sh` was not run because this story is scoped.
