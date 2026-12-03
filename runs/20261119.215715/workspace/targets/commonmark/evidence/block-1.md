# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 8699
- execution id: 20261119.222327.995Z-b9f5de3f

## Stories built
- Scaffold the Python project, environment, launcher layout and the commonmark_core package skeleton with its module contracts. (foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#d97fb695-f98f-55a9-9776-2ec9e89bb5a4: executable=python3; scope=test; authorization=existing Target environment
- ARCHITECTURE.md#5f00d48f-2146-5ea2-aa92-7757ac940c8a: executable=python3; scope=test; authorization=existing Target environment

## Reusable compacts
- ARCHITECTURE_compact.md

## Stacked context
- implements: python.md (SP 1491)
- compass: COMPASS.md (SP 905)
- implements: ARCHITECTURE.md (SP 3092)
- stack: common.md (SP 2776)

## Build directory changes
- .gitignore
- README.md
- commonmark
- commonmark_core/__init__.py
- commonmark_core/__main__.py
- commonmark_core/blocks.py
- commonmark_core/inlines.py
- commonmark_core/preprocess.py
- commonmark_core/render.py
- commonmark_core/textutil.py
- pyproject.toml
- tests/test_launcher.py
- tests/test_package_contracts.py
- tests/test_preprocess.py
- tests/test_textutil.py
- uv.lock

## Pre-build acceptance observation
- RED: d97fb695-f98f-55a9-9776-2ec9e89bb5a4 (ARCHITECTURE.md)
  intent: Every package module imports cleanly and exposes its documented entry function, and the package-level converter maps empty input to empty output.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "d97fb695-f98f-55a9-9776-2ec9e89bb5a4.py", line 15, in <module>
        module = importlib.import_module("commonmark_core." + module_name)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py", line 90, in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
      File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
      File "<frozen importlib._bootstrap>", line 1310, in _find_and_load_unlocked
      File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
      File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
      File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
      File "<frozen importlib._bootstrap>", line 1324, in _find_and_load_unlocked
    ModuleNotFoundError: No module named 'commonmark_core'
- RED: 5f00d48f-2146-5ea2-aa92-7757ac940c8a (ARCHITECTURE.md)
  intent: HTML escaping and URL encoding are reversible by the standard inverse operations, so no input character is lost and special characters do not survive raw.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "5f00d48f-2146-5ea2-aa92-7757ac940c8a.py", line 7, in <module>
        from commonmark_core import textutil
    ModuleNotFoundError: No module named 'commonmark_core'

## Post-build programmatic acceptance
- PASS: d97fb695-f98f-55a9-9776-2ec9e89bb5a4 (ARCHITECTURE.md)
  intent: Every package module imports cleanly and exposes its documented entry function, and the package-level converter maps empty input to empty output.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5f00d48f-2146-5ea2-aa92-7757ac940c8a (ARCHITECTURE.md)
  intent: HTML escaping and URL encoding are reversible by the standard inverse operations, so no input character is lost and special characters do not survive raw.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The directory is a clean git repo with only `pyproject.toml` and the staged `sources/`. I'll leave `sources/` untouched and build the package skeleton, launcher, tests, and environment.The `pyproject.toml` change is just uv's own edit, so I'll keep it. Next, the package modules.I see two problems in what I just wrote: `encode_url` has a redundant bounds expression and leaves a lone `%` unencoded, and `html.escape` also escapes `'`, which the architecture doesn't call for. Fixing both.Next, the launcher, `.gitignore`, and README.Now the test suite. The acceptance assertions from ARCHITECTURE.md are the gates; I'm also writing finer tests beside them, reading back return values and process exit status rather than scraping output.Now I'll make the launcher executable, sync the environment, and run the test suite plus the two declared acceptance checks.The tests can't import `commonmark_core` because the application root isn't on the path. The standard fix is `pythonpath = ["."]` in the pytest config.All 64 tests pass. Now I'll run the two declared acceptance checks verbatim from ARCHITECTURE.md (from a scratch directory outside the app), plus the launcher interface and the conformance entry point to see where it stands.Both declared acceptance checks pass. The conformance run fails as expected at this stage, since the parser is a pass-through. Let me confirm the final file set.The `sources/__pycache__` directory came from running the conformance harness. It's gitignored, but I'll remove it so `sources/` stays exactly as staged.RESULT: SUCCESS

The Python scaffold and `commonmark_core` skeleton are in place. Both declared acceptance checks pass. The conformance suite fails as expected, since this block only adds pass-through stages. One documentation item was not done (see BLOCKERS).

<reusable-compact filename="ARCHITECTURE.md">
Project: uv application (`package = false`), Python >=3.11, standard library only at runtime; dev dependency `pytest`; `pyproject.toml` + `uv.lock`; `.venv` via `uv venv`; `test_command: pytest -q` (tests/, pythonpath ".").
Entry: root executable `./commonmark` (POSIX sh; cds to its dir, prepends `.venv/bin` when present, `exec python3 -m commonmark_core`).
Package `commonmark_core`:
- `markdown_to_html(text: str) -> str` (pipeline: `split_lines(normalize_input(text))` -> `parse_blocks` -> `render_html`)
- `__main__.main() -> int`, `convert(bytes) -> bytes` (UTF-8 decode with errors="replace"; output UTF-8)
- `preprocess.normalize_input(str) -> str` (U+0000 -> U+FFFD); `preprocess.split_lines(str) -> list[str]` (LF, CR, CRLF; no trailing empty line)
- `blocks.Block(type, children, parent, is_open, raw_text, attrs)`; `blocks.Document(Block)` adds `refmap: dict[str, tuple[str, str]]`; `blocks.parse_blocks(lines: list[str]) -> Document` (pass-through)
- `inlines.Inline(type, text, children, attrs)`; `inlines.parse_inlines(text: str, refmap) -> list[Inline]` (pass-through)
- `render.render_html(Document) -> str` (pass-through, returns "")
- `textutil.escape_html(str) -> str` escapes & < > " only; `textutil.encode_url(str) -> str` percent-encodes outside safe set, keeps valid %XX, encodes lone %.
Obligations: no third-party runtime deps; no public Markdown implementation; `sources/` read-only.
</reusable-compact>

<blueprint-decisions>
[{"spec":"ARCHITECTURE.md","severity":"Low","subject":"Depth of skeleton implementations","decision":"parse_blocks, parse_inlines and render_html are pass-throughs as the spec requires. I fully implemented preprocess (normalize_input, split_lines) and textutil (escape_html, encode_url) because their declared round-trip behavior is small and fully specified; the AC checks depend on textutil. Acceptable, or should these revert to pass-throughs on replan?"},{"spec":"ARCHITECTURE.md","severity":"Low","subject":"Launcher environment activation","decision":"The launcher activates .venv by prepending .venv/bin to PATH and setting VIRTUAL_ENV, rather than sourcing activate, to stay safe under set -u. Behavior is equivalent for python3 resolution."}]
</blueprint-decisions>

FILES CHANGED:
- pyproject.toml (requires-python >=3.11, `package = false`, pytest config with `testpaths` and `pythonpath`, dev group `pytest`)
- uv.lock (new, via `uv add --dev pytest`)
- .gitignore
- README.md
- commonmark (executable POSIX launcher)
- commonmark_core/__init__.py
- commonmark_core/__main__.py
- commonmark_core/blocks.py
- commonmark_core/inlines.py
- commonmark_core/preprocess.py
- commonmark_core/render.py
- commonmark_core/textutil.py
- tests/test_package_contracts.py
- tests/test_preprocess.py
- tests/test_textutil.py
- tests/test_launcher.py

SUMMARY:
- Environment: `uv venv` created `.venv` (Python 3.12.13 satisfies >=3.11); `uv sync` and `uv lock --check` both succeed.
- `.venv/bin/pytest -q`: 64 passed, 0 failed (run after adding `pythonpath = ["."]`, which was needed for the package to import from tests).
- Declared acceptance checks, run verbatim from ARCHITECTURE.md with the venv Python from a scratch directory: `foundation-module-contracts` exit 0; `foundation-textutil-roundtrip` exit 0.
- Launcher: `./commonmark` with stdin `# Hi` exits 0 with empty stdout (expected for the pass-through); invalid UTF-8 input also exits 0.
- `sh sources/full_test.sh`: exit 1, "1 passed, 654 failed". Expected at this stage, since the parser is not implemented yet. This is not a verdict on this block.
- `sources/` is untouched. I removed the `sources/__pycache__` created by running the harness.
- Nothing was committed or staged, per the build rules.

BLOCKERS:
- ARCHITECTURE.md was not updated with the two-phase pipeline and module ownership table. The only copy lives in the protected Drydock blueprint directory (`workspace/targets/commonmark/blueprint/`), which the build write guardrail forbids modifying. The pipeline and ownership content is in the ARCHITECTURE.md reusable compact above for Drydock to record.
