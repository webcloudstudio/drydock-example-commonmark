# Evidence: Block 16 · Feature (block-16)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 8875
- execution id: 20261119.233110.703Z-54c200df

## Stories built
- Gate the complete inline-level sections of the corpus. (integration-inline-sections) [story]

## Acceptance tooling authorization
- FEATURE-InlineSectionsIntegration.md#afc9c948-4b96-550a-92cc-df0679526547: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#1b7c1455-b3e2-588b-9b7f-749aacc0aa72: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#5ca8ff1c-3ade-555f-9eeb-d847f825c7fb: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#a1e8034c-5609-5c1e-acaf-3120bb4934aa: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#aba5dac0-2df1-5a5d-bfeb-21ec11bcc55d: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#20bcf4ba-2250-5533-bf57-01650ee08c46: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#5eb719bc-a60d-5f84-800b-e0abba4defc8: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#80dedeb3-bf79-5670-b833-33cdc290d7ad: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#57b13743-1e9f-57aa-ad4c-e4e75ae17efc: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#acf61f3b-a4bd-5dac-bf8a-2fb2472fc74d: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#bfe39f29-1d7c-5655-bbad-bf6fe6bf34c8: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#d3de2cf2-f283-54cc-96a2-7d3ef0d67478: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#229e74ab-d116-5c0b-bce2-f433cd3125f7: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#85152e17-d6bd-553f-8c40-9228833f4fa9: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-InlineSectionsIntegration.md#ff543fc3-bd3d-5c68-9950-bb3395550b00: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-InlineSectionsIntegration.md (SP 4258)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- tests/test_inline_sections_integration.py

## Pre-build acceptance observation
- GREEN (prepassed): afc9c948-4b96-550a-92cc-df0679526547 (FEATURE-InlineSectionsIntegration.md)
  intent: All examples of the setext headings section pass, including those using emphasis, code spans, raw HTML and escapes.
  return code: 0
  stdout:
    27 passed, 0 failed, 0 errored, 628 skipped
- GREEN (prepassed): 1b7c1455-b3e2-588b-9b7f-749aacc0aa72 (FEATURE-InlineSectionsIntegration.md)
  intent: Block structure takes precedence over inline structure, as the precedence section shows.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 5ca8ff1c-3ade-555f-9eeb-d847f825c7fb (FEATURE-InlineSectionsIntegration.md)
  intent: Inlines are parsed left to right, so a code span closes before a stray backtick is read.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): a1e8034c-5609-5c1e-acaf-3120bb4934aa (FEATURE-InlineSectionsIntegration.md)
  intent: Backslash escapes work in text, URLs, titles, labels and info strings, and not in code, autolinks or raw HTML.
  return code: 0
  stdout:
    13 passed, 0 failed, 0 errored, 642 skipped
- GREEN (prepassed): aba5dac0-2df1-5a5d-bfeb-21ec11bcc55d (FEATURE-InlineSectionsIntegration.md)
  intent: Entity and numeric character references decode in text, URLs, titles and info strings, and stay literal in code.
  return code: 0
  stdout:
    17 passed, 0 failed, 0 errored, 638 skipped
- GREEN (prepassed): 20bcf4ba-2250-5533-bf57-01650ee08c46 (FEATURE-InlineSectionsIntegration.md)
  intent: Code spans open and close on equal-length backtick strings, with the documented space stripping and line ending handling.
  return code: 0
  stdout:
    22 passed, 0 failed, 0 errored, 633 skipped
- GREEN (prepassed): 5eb719bc-a60d-5f84-800b-e0abba4defc8 (FEATURE-InlineSectionsIntegration.md)
  intent: Emphasis and strong emphasis follow the flanking-run rules and the delimiter-run algorithm.
  return code: 0
  stdout:
    132 passed, 0 failed, 0 errored, 523 skipped
- GREEN (prepassed): 80dedeb3-bf79-5670-b833-33cdc290d7ad (FEATURE-InlineSectionsIntegration.md)
  intent: Inline links and full, collapsed and shortcut reference links resolve destinations, titles and labels correctly.
  return code: 0
  stdout:
    90 passed, 0 failed, 0 errored, 565 skipped
- GREEN (prepassed): 57b13743-1e9f-57aa-ad4c-e4e75ae17efc (FEATURE-InlineSectionsIntegration.md)
  intent: Images render with plain-text alt content for inline, reference, collapsed and shortcut forms.
  return code: 0
  stdout:
    22 passed, 0 failed, 0 errored, 633 skipped
- GREEN (prepassed): acf61f3b-a4bd-5dac-bf8a-2fb2472fc74d (FEATURE-InlineSectionsIntegration.md)
  intent: URI and email autolinks are recognised, and malformed ones are left as escaped text.
  return code: 0
  stdout:
    19 passed, 0 failed, 0 errored, 636 skipped
- GREEN (prepassed): bfe39f29-1d7c-5655-bbad-bf6fe6bf34c8 (FEATURE-InlineSectionsIntegration.md)
  intent: Valid inline HTML tags, comments, instructions, declarations and CDATA pass through, and invalid ones are escaped.
  return code: 0
  stdout:
    21 passed, 0 failed, 0 errored, 634 skipped
- GREEN (prepassed): d3de2cf2-f283-54cc-96a2-7d3ef0d67478 (FEATURE-InlineSectionsIntegration.md)
  intent: Two trailing spaces or a backslash before a line ending give a hard break inside a block, but not at the block end or inside code and tags.
  return code: 0
  stdout:
    15 passed, 0 failed, 0 errored, 640 skipped
- GREEN (prepassed): 229e74ab-d116-5c0b-bce2-f433cd3125f7 (FEATURE-InlineSectionsIntegration.md)
  intent: Ordinary line endings become soft breaks, with spaces around them removed.
  return code: 0
  stdout:
    2 passed, 0 failed, 0 errored, 653 skipped
- GREEN (prepassed): 85152e17-d6bd-553f-8c40-9228833f4fa9 (FEATURE-InlineSectionsIntegration.md)
  intent: Characters with no special meaning, including non-ASCII letters and repeated spaces, pass through as plain text.
  return code: 0
  stdout:
    3 passed, 0 failed, 0 errored, 652 skipped
- GREEN (prepassed): ff543fc3-bd3d-5c68-9950-bb3395550b00 (FEATURE-InlineSectionsIntegration.md)
  intent: Every HTML5 named entity in the standard library table, written as its own paragraph, renders as the decoded character.
  return code: 0
  stdout:
    2125 entities, 2125 paragraphs
    0 mismatches

## Post-build programmatic acceptance
- PASS: afc9c948-4b96-550a-92cc-df0679526547 (FEATURE-InlineSectionsIntegration.md)
  intent: All examples of the setext headings section pass, including those using emphasis, code spans, raw HTML and escapes.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    27 passed, 0 failed, 0 errored, 628 skipped
- PASS: 1b7c1455-b3e2-588b-9b7f-749aacc0aa72 (FEATURE-InlineSectionsIntegration.md)
  intent: Block structure takes precedence over inline structure, as the precedence section shows.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5ca8ff1c-3ade-555f-9eeb-d847f825c7fb (FEATURE-InlineSectionsIntegration.md)
  intent: Inlines are parsed left to right, so a code span closes before a stray backtick is read.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a1e8034c-5609-5c1e-acaf-3120bb4934aa (FEATURE-InlineSectionsIntegration.md)
  intent: Backslash escapes work in text, URLs, titles, labels and info strings, and not in code, autolinks or raw HTML.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    13 passed, 0 failed, 0 errored, 642 skipped
- PASS: aba5dac0-2df1-5a5d-bfeb-21ec11bcc55d (FEATURE-InlineSectionsIntegration.md)
  intent: Entity and numeric character references decode in text, URLs, titles and info strings, and stay literal in code.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    17 passed, 0 failed, 0 errored, 638 skipped
- PASS: 20bcf4ba-2250-5533-bf57-01650ee08c46 (FEATURE-InlineSectionsIntegration.md)
  intent: Code spans open and close on equal-length backtick strings, with the documented space stripping and line ending handling.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    22 passed, 0 failed, 0 errored, 633 skipped
- PASS: 5eb719bc-a60d-5f84-800b-e0abba4defc8 (FEATURE-InlineSectionsIntegration.md)
  intent: Emphasis and strong emphasis follow the flanking-run rules and the delimiter-run algorithm.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    132 passed, 0 failed, 0 errored, 523 skipped
- PASS: 80dedeb3-bf79-5670-b833-33cdc290d7ad (FEATURE-InlineSectionsIntegration.md)
  intent: Inline links and full, collapsed and shortcut reference links resolve destinations, titles and labels correctly.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    90 passed, 0 failed, 0 errored, 565 skipped
- PASS: 57b13743-1e9f-57aa-ad4c-e4e75ae17efc (FEATURE-InlineSectionsIntegration.md)
  intent: Images render with plain-text alt content for inline, reference, collapsed and shortcut forms.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    22 passed, 0 failed, 0 errored, 633 skipped
- PASS: acf61f3b-a4bd-5dac-bf8a-2fb2472fc74d (FEATURE-InlineSectionsIntegration.md)
  intent: URI and email autolinks are recognised, and malformed ones are left as escaped text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    19 passed, 0 failed, 0 errored, 636 skipped
- PASS: bfe39f29-1d7c-5655-bbad-bf6fe6bf34c8 (FEATURE-InlineSectionsIntegration.md)
  intent: Valid inline HTML tags, comments, instructions, declarations and CDATA pass through, and invalid ones are escaped.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    21 passed, 0 failed, 0 errored, 634 skipped
- PASS: d3de2cf2-f283-54cc-96a2-7d3ef0d67478 (FEATURE-InlineSectionsIntegration.md)
  intent: Two trailing spaces or a backslash before a line ending give a hard break inside a block, but not at the block end or inside code and tags.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    15 passed, 0 failed, 0 errored, 640 skipped
- PASS: 229e74ab-d116-5c0b-bce2-f433cd3125f7 (FEATURE-InlineSectionsIntegration.md)
  intent: Ordinary line endings become soft breaks, with spaces around them removed.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    2 passed, 0 failed, 0 errored, 653 skipped
- PASS: 85152e17-d6bd-553f-8c40-9228833f4fa9 (FEATURE-InlineSectionsIntegration.md)
  intent: Characters with no special meaning, including non-ASCII letters and repeated spaces, pass through as plain text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    3 passed, 0 failed, 0 errored, 652 skipped
- PASS: ff543fc3-bd3d-5c68-9950-bb3395550b00 (FEATURE-InlineSectionsIntegration.md)
  intent: Every HTML5 named entity in the standard library table, written as its own paragraph, renders as the decoded character.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    2125 entities, 2125 paragraphs
    0 mismatches

## Build summary
I'll start by checking the build directory's current state and the staged sources.The core pipeline is in place. Next I'll run each inline section through the staged runner to see where things stand before changing anything.Every inline section already passes through the runner. Next I'll check the all-entities requirement and the existing test suite.All 14 inline selectors pass, all 2125 HTML5 entities decode correctly, and the existing suite is green at 1141 tests. The block has no integration test file for its own criteria yet, so I'll check the escaping behavior the spec calls for, then write one.Escaping is correct, and the output is clean. The block's acceptance checks have no test file yet, so I'll write one that mirrors the existing block-section integration test. It covers each section with its own parametrized case, plus a dump check that the selectors own examples and a stricter entity check that reads the output back and verifies escaping.Block 16 is built and verified: the inline-level sections of the corpus pass under scoped runs, and the entity check passes for all 2125 HTML5 names. I didn't need to change any product code, because the existing inline implementation already satisfied these sections. The one new file is the integration test that gates them.

**What I checked**
- Each of the 14 scoped selectors (the 13 inline sections in the story plus Setext headings from the acceptance criteria) passes completely. Example counts: Precedence 1, Inlines 1, Backslash escapes 13, Entity refs 17, Code spans 22, Emphasis 132, Links 90, Images 22, Autolinks 19, Raw HTML 21, Hard breaks 15, Soft breaks 2, Textual content 3, Setext 27.
- All 2125 `html5` entries ending in `;` render as one paragraph each, and each decodes back to the table value. `&`, `<`, `>` and `"` stay escaped in the output.
- Full `pytest -q`: 1178 passed, including the 37 new tests.
- Full conformance run (`sh sources/full_test.sh`): `655 passed, 0 failed, 0 errored, 0 skipped`. I piped that run through `tail`, so the `rc=0` I printed is tail's exit code, not the script's. The runner's tally line matches the clean-run check the script looks for.

**Files changed**
- `tests/test_inline_sections_integration.py` (new, untracked): this is the test file for the block's acceptance criteria. It runs each selector through the runner and checks the exit status. A dump check confirms each selector owns examples, and a negative case confirms a non-matching selector owns none. It also checks that every named entity renders as its decoded character, and that the markup entities stay escaped.

**Choices I made**
- I wrote the entity checks against the launcher through stdin and stdout, then read the paragraphs back. I did not call the in-process function.
- I left `sources/` and everything else untouched. I did not commit, per the build instructions.

Nothing is blocked, and no acceptance criterion needs flagging as broken.
