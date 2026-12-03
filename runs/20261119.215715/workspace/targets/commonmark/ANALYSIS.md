# Blueprint Analysis: commonmark

## Commander Expectations

- assert the product is an executable named `commonmark` at the application root that reads Markdown on standard input and writes HTML on standard output
- assert the parser implements CommonMark 0.31.2 from the supplied specification
- assert no public Markdown implementation is used
- assert every example in the supplied conformance suite passes when `sh sources/full_test.sh` runs unfiltered
- assert the supplied scoring assets are never modified
- assert a concise README describes the standard-input/standard-output interface

## Crew

| Crew | Charge |
|---|---|
| Commander | Defines intent and decides what done means. |
| Team Lead | Confirms epic completeness and stakeholder expectations. |
| Planning Crew | Authors atomic specifications and the ordered Manifest. |
| Shipyard Crew | Builds the tickets without synchronous Commander access. |

## Story List

### Feature: Command-Line Interface

| ID | Story | High-level AC |
|---|---|---|
| CLI-001 | Executable reads Markdown on stdin and writes HTML on stdout | `./commonmark` is executable at the application root, reads UTF-8 Markdown from stdin, writes HTML to stdout, and exits 0 on success; README describes the interface |

### Feature: Leaf Blocks

| ID | Story | High-level AC |
|---|---|---|
| LEAF-001 | Paragraphs and blank lines | Every example in the `Paragraphs` and `Blank lines` sections passes |
| LEAF-002 | Thematic breaks | Every example in the `Thematic breaks` section passes |
| LEAF-003 | ATX headings | Every example in the `ATX headings` section passes |
| LEAF-004 | Setext headings | Every example in the `Setext headings` section passes |
| LEAF-005 | Indented code blocks | Every example in the `Indented code blocks` section passes |
| LEAF-006 | Fenced code blocks | Every example in the `Fenced code blocks` section passes |
| LEAF-007 | HTML blocks | Every example in the `HTML blocks` section passes, covering all seven start/end condition kinds |
| LEAF-008 | Link reference definitions | Every example in the `Link reference definitions` section passes |

### Feature: Container Blocks

| ID | Story | High-level AC |
|---|---|---|
| CONT-001 | Block quotes with lazy continuation | Every example in the `Block quotes` section passes |
| CONT-002 | List items | Every example in the `List items` section passes, including indentation rules, blank-line starts, and lazy continuation |
| CONT-003 | Lists, list types, and tight/loose rendering | Every example in the `Lists` section passes |
| CONT-004 | Tab handling in block structure | Every example in the `Tabs` section passes |

### Feature: Inline Parsing

| ID | Story | High-level AC |
|---|---|---|
| INL-001 | Inline text, soft line breaks, and block-over-inline precedence | Every example in the `Precedence`, `Inlines`, `Soft line breaks`, and `Textual content` sections passes |
| INL-002 | Backslash escapes | Every example in the `Backslash escapes` section passes |
| INL-003 | Entity and numeric character references | Every example in the `Entity and numeric character references` section passes |
| INL-004 | Code spans | Every example in the `Code spans` section passes |
| INL-005 | Emphasis and strong emphasis (delimiter-run algorithm) | Every example in the `Emphasis and strong emphasis` section passes |
| INL-006 | Inline links with destination and title parsing | Inline-link examples in the `Links` section pass |
| INL-007 | Reference links: full, collapsed, shortcut | Every example in the `Links` section passes |
| INL-008 | Images | Every example in the `Images` section passes |
| INL-009 | Autolinks | Every example in the `Autolinks` section passes |
| INL-010 | Raw inline HTML | Every example in the `Raw HTML` section passes |
| INL-011 | Hard line breaks | Every example in the `Hard line breaks` section passes |

### Feature: Final Verification

| ID | Story | High-level AC |
|---|---|---|
| VERIFY-001 | Complete conformance suite passes | `sh sources/full_test.sh` runs unfiltered, its output is printed, and its exit status is 0; carries Sea Trials: st-001 |

## Story Guidance

Named stories planning must produce. Authoritative record: `STORY_GUIDANCE.json`.

None.

## Surfaced Acceptance Criteria

| ID | Story ID | Criterion |
|---|---|---|
| AC-001 | CLI-001 | The program exits with status 0 for any valid UTF-8 input, including empty input, which produces empty output |
| AC-002 | CLI-001 | The U+0000 character in input is replaced with U+FFFD in output |
| AC-003 | CLI-001 | Line feed, carriage return, and carriage-return-plus-line-feed are each treated as a line ending |
| AC-004 | INL-003 | Every valid HTML5 named entity, including those mapping to multiple code points, is recognized without relying on any Markdown library |

## Source Inventory

| Path | Content kind | Disposition | Reason |
|---|---|---|---|
| `sources/INSTRUCTIONS.md` | markdown | analyzed | readable UTF-8 |
| `sources/cmark.py` | code | analyzed | readable UTF-8 |
| `sources/full_test.sh` | code | analyzed | readable UTF-8 |
| `sources/normalize.py` | code | analyzed | readable UTF-8 |
| `sources/spec.txt` | text | chunked | split into 18 bounded chunks |
| `sources/spec_tests.py` | code | analyzed | readable UTF-8 |

## Relationship Model

| Source or group | Relationship type | Related source or group | Evidence | Delivery implication |
|---|---|---|---|---|
| sources/INSTRUCTIONS.md | instruction-to-test | sources/full_test.sh | "Create one terminal verification story ... runs `sh sources/full_test.sh`" | One terminal Suite: full story depends on all implementation stories |
| sources/full_test.sh | test-kit-to-implementation | ./commonmark | Checks `[ -x ./commonmark ]` then runs `spec_tests.py --program "$PWD/commonmark"` | Executable at application root is the single deliverable |
| sources/full_test.sh | dependency | sources/spec_tests.py, sources/spec.txt | Invokes `python3 sources/spec_tests.py --program ... --spec sources/spec.txt` | All must be staged |
| sources/spec_tests.py | dependency | sources/cmark.py, sources/normalize.py | `from cmark import CMark`, `from normalize import normalize_html` | Both helpers must be staged and importable via PYTHONPATH |
| sources/spec_tests.py | parser-to-normalizer | sources/normalize.py | Compares `normalize_html` of actual and expected HTML | Output need only match after normalization |
| sources/spec.txt | reference-to-replacement | ./commonmark | Examples are the conformance tests; Appendix describes the parsing strategy | Stories follow section headings that own examples |
| sources/spec.txt (Appendix) | instruction-to-test | INL-005, INL-006, INL-007 | Delimiter stack and look-for-link algorithms | Follow the appendix algorithms directly |

## Source Roles

| Path | Role | Plan disposition | Build disposition |
|---|---|---|---|
| sources/INSTRUCTIONS.md | source reference | context | prompt-only |
| sources/spec.txt | normative specification and conformance test suite | context | stage |
| sources/spec_tests.py | conformance harness | context | stage |
| sources/cmark.py | test helper | context | stage |
| sources/normalize.py | test helper | context | stage |
| sources/full_test.sh | conformance harness | context | stage |

## Planning Instructions

### Delivery Shape

A single executable `commonmark` at the application root reads UTF-8 Markdown from stdin and writes HTML to stdout. Internally there are two phases: block structure first (leaf blocks, containers, link reference definitions), then inline parsing over paragraph and heading contents using the collected reference map. Python is proposed as the implementation language because the supplied harness already requires python3; the executable can be a launcher script.

### Story Realization Map

- CLI-001: capability. Application entry point, stdin/stdout, README. Evidence: sources/INSTRUCTIONS.md, sources/full_test.sh, sources/spec.txt (Characters and lines, Insecure characters).
- LEAF-001 to LEAF-008: block capabilities. Evidence: sources/spec.txt `Leaf blocks` sections of the same names.
- CONT-001 to CONT-004: block capabilities. Evidence: sources/spec.txt `Container blocks` and `Tabs`, plus Appendix phase 1.
- INL-001 to INL-011: inline capabilities. Evidence: sources/spec.txt `Inlines` and related sections, plus Appendix phase 2 and delimiter and link algorithms.
- VERIFY-001: acceptance contract. Evidence: sources/INSTRUCTIONS.md, sources/full_test.sh.

### Test and Acceptance Strategy

Each implementation story runs `sources/spec_tests.py` with `--pattern` naming only headings that own examples (for example `ATX headings`, `List items`) and declares `Suite: scoped`. Chapter headings such as `Leaf blocks` own no examples and must not be selected. Where a section is shared by more than one story (`Links`), the later story owns the full-section selector. The only `Suite: full` check is VERIFY-001, which runs `sh sources/full_test.sh`, prints stdout and stderr, and asserts only `result.returncode == 0`. No scoped check invokes `full_test.sh`. No file-presence or staged-asset checks are added. Final project verification is Sea Trial st-001.

### Sequencing and Dependencies

- CLI-001 precedes all other stories.
- Block stories precede inline stories that rely on them.
- LEAF-001 precedes other block stories.
- CONT-001 and CONT-002 precede CONT-003 and CONT-004.
- INL-001 precedes INL-002 to INL-011.
- INL-004, INL-009, and INL-010 precede INL-005, which precedes INL-006.
- INL-006 and LEAF-008 precede INL-007; INL-006 and INL-007 precede INL-008.
- INL-011 follows INL-004 and INL-010.
- Staged assets (`sources/spec.txt`, `spec_tests.py`, `cmark.py`, `normalize.py`, `full_test.sh`) are read-only and must exist before any check runs.
- VERIFY-001 depends on every other story.

### Source Conflicts and Gaps

No cross-source conflicts. The implementation language is not stated; Python is proposed in `TECHNOLOGY_STACK.md` and is editable by the Commander. The scoring assets are hash-verified and restored before grading, so the build may not modify them.

## Analysis Notes
generated: 2026-11-19
blueprint: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/workspace/targets/commonmark/blueprint

Quality: Ready
  blockers: 0
  questions: 0
  features: 5
  stories: 25
  stack: Python (proposed; not declared in sources)
  display_name: not proposed
  short_description: A CommonMark 0.31.2 parser executable that reads Markdown on standard input and writes HTML on standard output.

Project type: cli. The README is not an acceptance criterion. `sources/INSTRUCTIONS.md` is not staged into the application. Story count is below the 80-story sanity threshold.
