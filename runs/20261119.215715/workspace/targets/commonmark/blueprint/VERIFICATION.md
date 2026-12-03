---
drydock_blueprint_id: 6495d3ff-dfd9-456e-8ea9-2c7a6ceba379
drydock_core_id: 6495d3ff-dfd9-456e-8ea9-2c7a6ceba379
---
# FEATURE: Verification

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Terminal release gate that runs the complete supplied CommonMark conformance suite. |

## Purpose

This is the terminal story. Every block, inline and integration story precedes it. It confirms that `./commonmark` passes the complete unfiltered conformance suite through the supplied scoring entry point `sh sources/full_test.sh`.

Sea Trials: st-001

## Behavior

- `sh sources/full_test.sh` runs from the application root with the inherited environment.
- The script and every other file under `sources/` are supplied and read-only. They are neither authored nor modified here.

## Programmatic Acceptance

=== AC full-conformance ===
Intent: The completed parser passes the entire supplied conformance suite when run through the supplied scoring script.
Suite: full
Requires: executable=sh; scope=test

import subprocess
import sys

result = subprocess.run(["sh", "sources/full_test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr, file=sys.stderr)
assert result.returncode == 0
=== END AC full-conformance ===

## User Acceptance

- None.

## Guardrails

- Never modify `sources/full_test.sh`, `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py` or `sources/spec.txt`.
- Never filter tests or special-case spec examples to pass the suite.
- No public Markdown implementation may be used.
