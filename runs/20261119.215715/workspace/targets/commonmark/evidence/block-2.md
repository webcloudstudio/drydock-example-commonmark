# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 6456
- execution id: 20261119.222533.513Z-602e9e94

## Stories built
- Provide the executable `commonmark` that reads UTF-8 Markdown on stdin and writes HTML on stdout, with input normalization and a README. (cli-001) [story]

## Acceptance tooling authorization
- FEATURE-Cli.md#54bf8128-4592-537e-80d0-4706d327951f: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Cli.md#1cae01b8-acf9-5e50-b457-efeb00087b93: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Cli.md#ba66e83a-4de5-5f33-b235-67a6f9be232c: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Cli.md#2ccfe8c9-8d73-55c6-b971-be2a1816d497: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Cli.md#34092ccf-8500-51a8-a516-7d0d9dbc3578: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Cli.md (SP 1799)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- tests/test_cli.py

## Pre-build acceptance observation
- GREEN (prepassed): 54bf8128-4592-537e-80d0-4706d327951f (FEATURE-Cli.md)
  intent: Every U+0000 in the input becomes U+FFFD and no other character changes.
  return code: 0
- GREEN (prepassed): 1cae01b8-acf9-5e50-b457-efeb00087b93 (FEATURE-Cli.md)
  intent: LF, CR, and CRLF each end a line, and the lines come back without their endings.
  return code: 0
- GREEN (prepassed): ba66e83a-4de5-5f33-b235-67a6f9be232c (FEATURE-Cli.md)
  intent: Empty standard input produces empty standard output and exit status 0.
  return code: 0
  stdout:
    b''
  stderr:
    b''
- GREEN (prepassed): 2ccfe8c9-8d73-55c6-b971-be2a1816d497 (FEATURE-Cli.md)
  intent: Valid UTF-8 input including a non-ASCII character is accepted and yields UTF-8 output with exit status 0.
  return code: 0
  stdout:
    b''
  stderr:
    b''
- GREEN (prepassed): 34092ccf-8500-51a8-a516-7d0d9dbc3578 (FEATURE-Cli.md)
  intent: Input containing a NUL byte is processed successfully with exit status 0.
  return code: 0
  stdout:
    b''
  stderr:
    b''

## Post-build programmatic acceptance
- PASS: 54bf8128-4592-537e-80d0-4706d327951f (FEATURE-Cli.md)
  intent: Every U+0000 in the input becomes U+FFFD and no other character changes.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1cae01b8-acf9-5e50-b457-efeb00087b93 (FEATURE-Cli.md)
  intent: LF, CR, and CRLF each end a line, and the lines come back without their endings.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ba66e83a-4de5-5f33-b235-67a6f9be232c (FEATURE-Cli.md)
  intent: Empty standard input produces empty standard output and exit status 0.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b''
  stderr:
    b''
- PASS: 2ccfe8c9-8d73-55c6-b971-be2a1816d497 (FEATURE-Cli.md)
  intent: Valid UTF-8 input including a non-ASCII character is accepted and yields UTF-8 output with exit status 0.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b''
  stderr:
    b''
- PASS: 34092ccf-8500-51a8-a516-7d0d9dbc3578 (FEATURE-Cli.md)
  intent: Input containing a NUL byte is processed successfully with exit status 0.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    b''
  stderr:
    b''

## Build summary
I'll start by inspecting the build directory and the staged sources.The application already has `commonmark`, `commonmark_core/`, and `tests/` from block 1. I'll read the existing files before changing anything.Block 1 already left most of the block-2 surface in place: the launcher, `__main__.convert/main`, `normalize_input`/`split_lines`, and a README. Next I'll check whether the existing tests pass and whether the declared acceptance checks hold.The 64 project tests pass. The conformance runner reports 654 failures, which is expected: the parser is still pass-through and block 2 declares no suite gate. Now I'll run the five declared acceptance criteria. I'm extracting them from the spec into a scratch directory outside the application.The awk split used the wrong field, so all criteria landed in one file. I'll fix the field index and rerun.All five declared criteria pass. Existing tests don't yet exercise `convert()` or `main()` directly, nor the launcher's no-`.venv` path, nor the empty-stderr contract. I'll add a test module for those public entry points and the launcher behaviors.Now I'll run the full project suite, including the new module.All 81 tests pass and the five criteria still pass. I'll confirm the only change in the application is the new test file.Block 2 is verified. The CLI code was already in place from block 1, so this step added the test module that covers its public entry points.

Checks I ran:
- `pytest -q` in `.venv`: 81 passed (64 existing, 17 new in `tests/test_cli.py`).
- The five declared criteria (`cli-nul-replacement`, `cli-line-endings`, `cli-empty-input`, `cli-utf8-input-exit-zero`, `cli-nul-input-exit-zero`): all exit 0. I extracted them from `FEATURE-Cli.md` and ran them from the application root.
- `sh sources/full_test.sh`: 654 failed, 1 passed. This is expected, since `parse_blocks` and `render_html` are still pass-through stubs. Block 2 declares no suite gate, so I did not treat this as a block failure.

RESULT: SUCCESS

FILES CHANGED:
- tests/test_cli.py

SUMMARY:
The `commonmark` launcher, `commonmark_core.__main__` (`convert`, `main`), `preprocess` (`normalize_input`, `split_lines`) and `README.md` already existed and matched the FEATURE-Cli spec, so I left them unchanged. The new `tests/test_cli.py` covers `convert` and `main` directly (empty, UTF-8, invalid UTF-8, NUL, and reading all of stdin). It also covers launcher behavior: empty stderr on success, CRLF input, ignored extra arguments, and running from a copy with no `.venv`. Each test reads back the return value, written bytes, or exit status.

Choices I made:
- I wrote the new tests against the public functions and launcher, not against internal helpers.
- The `.venv`-less launcher test copies the launcher and package into a temp directory rather than moving the real `.venv`.

No git add or commit was run; the only change is the untracked test file.
