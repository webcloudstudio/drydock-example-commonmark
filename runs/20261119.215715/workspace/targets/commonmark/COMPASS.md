# COMPASS: commonmark

## Compass
This product is a CommonMark 0.31.2 parser delivered as a single executable named `commonmark` at the application root. It reads UTF-8 Markdown on standard input and writes HTML on standard output. It is built from the supplied specification, following its two-phase approach: block structure first, then inline parsing. Success means the supplied, unfiltered conformance suite passes completely.

## Constraints
- The deliverable is an executable `commonmark` at the application root; `sh sources/full_test.sh` is the sole scoring entry point.
- The specification text is normative, including the appendix parsing strategy and delimiter and link algorithms.
- Output is compared after HTML normalization by the supplied normalizer.
- Input is UTF-8; U+0000 becomes U+FFFD.
- Provide a concise README describing the stdin/stdout interface.

## Guardrails
- Never use a public Markdown implementation.
- Never modify `sources/full_test.sh`, `sources/spec_tests.py`, `sources/cmark.py`, `sources/normalize.py`, or `sources/spec.txt`; they are hash-verified and restored before grading.
- Never change the entry point, filter tests, or special-case spec examples to pass the suite.

<!-- drydock:build-write-guardrail:start -->
## Build Write Guardrail

- Authorized build directory: `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/commonmark`
- Authorized Target directory: `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark`
- Build agents have permission to create, modify, and remove files required by the active build block inside these authorized directories.
- No path outside these authorized directories may be modified.
- Protected Drydock artifacts:
  - `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/blueprint/`
  - `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/MANIFEST.md`
  - `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/COMPASS.md`
  - `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/QuarterDeck/`
  - `/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/evidence/`
<!-- drydock:build-write-guardrail:end -->
