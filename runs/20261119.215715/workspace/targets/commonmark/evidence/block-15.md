# Evidence: Block 15 · Feature (block-15)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 6657
- execution id: 20261119.232743.935Z-caf80592

## Stories built
- Gate the complete block-level sections of the corpus once inline parsing is available. (integration-block-sections) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-BlockSectionsIntegration.md (SP 2020)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- tests/test_block_sections_integration.py

## Pre-build acceptance observation
- GREEN (prepassed): 8adc9c18-9830-594b-ae35-912be6326e99 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Tabs section renders correctly, including tabs in code blocks, block quotes, list items and headings.
  return code: 0
  stdout:
    11 passed, 0 failed, 0 errored, 644 skipped
- GREEN (prepassed): 1a05b803-d9f5-5146-b83a-809a92ee95d1 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the ATX headings section renders correctly, including inline content in headings and closing sequences.
  return code: 0
  stdout:
    18 passed, 0 failed, 0 errored, 637 skipped
- GREEN (prepassed): 106c8bb5-0550-5f00-ab95-6d5ce0069822 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Paragraphs section renders correctly, including indentation and hard breaks inside paragraphs.
  return code: 0
  stdout:
    8 passed, 0 failed, 0 errored, 647 skipped
- GREEN (prepassed): 7f6d07e8-cbc1-5d5e-b817-4b8ff03b1a5f (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Blank lines section renders correctly, including leading and trailing blank lines being ignored.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 1c52cd6f-71d4-59b1-9165-4dc4df40b67c (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Block quotes section renders correctly, including lazy continuation and nesting.
  return code: 0
  stdout:
    25 passed, 0 failed, 0 errored, 630 skipped
- GREEN (prepassed): 64780d72-c16a-536c-b608-87794ed7588a (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Lists section renders correctly, including list types, start numbers and tight versus loose rendering.
  return code: 0
  stdout:
    26 passed, 0 failed, 0 errored, 629 skipped
- GREEN (prepassed): 8193d427-0a4f-5ad4-a022-11686b669ecd (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the HTML blocks section renders correctly across all seven start and end condition kinds, including inline content after blocks end.
  return code: 0
  stdout:
    46 passed, 0 failed, 0 errored, 609 skipped

## Post-build programmatic acceptance
- PASS: 8adc9c18-9830-594b-ae35-912be6326e99 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Tabs section renders correctly, including tabs in code blocks, block quotes, list items and headings.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    11 passed, 0 failed, 0 errored, 644 skipped
- PASS: 1a05b803-d9f5-5146-b83a-809a92ee95d1 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the ATX headings section renders correctly, including inline content in headings and closing sequences.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    18 passed, 0 failed, 0 errored, 637 skipped
- PASS: 106c8bb5-0550-5f00-ab95-6d5ce0069822 (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Paragraphs section renders correctly, including indentation and hard breaks inside paragraphs.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    8 passed, 0 failed, 0 errored, 647 skipped
- PASS: 7f6d07e8-cbc1-5d5e-b817-4b8ff03b1a5f (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Blank lines section renders correctly, including leading and trailing blank lines being ignored.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1c52cd6f-71d4-59b1-9165-4dc4df40b67c (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Block quotes section renders correctly, including lazy continuation and nesting.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    25 passed, 0 failed, 0 errored, 630 skipped
- PASS: 64780d72-c16a-536c-b608-87794ed7588a (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the Lists section renders correctly, including list types, start numbers and tight versus loose rendering.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    26 passed, 0 failed, 0 errored, 629 skipped
- PASS: 8193d427-0a4f-5ad4-a022-11686b669ecd (FEATURE-BlockSectionsIntegration.md)
  intent: Every example in the HTML blocks section renders correctly across all seven start and end condition kinds, including inline content after blocks end.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    46 passed, 0 failed, 0 errored, 609 skipped

## Build summary
The existing suite passes (1114 tests). Now I'll run the conformance runner scoped to each block-level section, using the same anchored patterns as the acceptance criteria.All 13 sections exit 0. Before trusting that, I need to confirm the runner actually executed examples for each selector and didn't match nothing.The selectors match real examples (e.g. Lists = 26, HTML blocks = 46), so the zero exit codes are meaningful. Next I'll capture the summary counts for the record and check how the existing tests are written so I can add an integration test in the same style.Every block-level section passes with zero failures, so there are no cross-feature defects to fix and no code changes are needed in the product. The step still requires deterministic tests that prove each declared assertion, so I'll add one integration test module. It checks the runner's exit status, and it also uses the JSON dump to confirm each anchored selector owns examples, so a vacuous pass can't count.RESULT: SUCCESS

FILES CHANGED:
- tests/test_block_sections_integration.py

SUMMARY:
All 13 block-level sections pass completely against `./commonmark` when the supplied runner is scoped to each anchored selector. Each run exited 0 with zero failures and zero errors. Pass counts: Tabs 11, Thematic breaks 19, ATX headings 18, Setext headings 27, Indented code blocks 12, Fenced code blocks 29, HTML blocks 46, Link reference definitions 27, Paragraphs 8, Blank lines 1, Block quotes 25, List items 48, Lists 26. Because no section failed, I made no changes to product code and did not touch `sources/`.

I added `tests/test_block_sections_integration.py`, which has three kinds of test:
- For each of the 13 selectors, the runner's JSON dump must contain at least one example. This stops an empty match from passing vacuously.
- For each selector, the runner's exit status must be 0.
- One combined run covers all 13 selectors together.

Checks run:
- `pytest -q tests/test_block_sections_integration.py`: 27 passed.
- `pytest -q` (full project suite): 1141 passed, up from 1114 before this step.
- The 13 scoped runner invocations were run directly and all exited 0.

The seven acceptance criteria in FEATURE-BlockSectionsIntegration.md (Tabs, ATX, Paragraphs, Blank lines, Block quotes, Lists, HTML blocks) are covered by the same runner calls with the same anchored patterns. Drydock executes them itself, so their verdicts are not mine to report. I did not run the unscoped `sources/full_test.sh`, since this story is scoped. No git add or commit was performed.

BLOCKERS:
- None.
