# Scorecard: commonmark

## Specification

> **NOT YET RUN**
> drydock score spec commonmark

## Acceptance

> **PASSED**
> drydock score ac commonmark · 2026-11-19T23:43:58.580+00:00

PASS 292   FAIL 0   UNVERIFIED 0   PREPASSED 96   (388 AC total)

## Build

> **RECORDED**
> drydock score build commonmark

Blocks: 17   Repaired: 0   Failed: 0
Tokens: 20,471,631 (cached 19,830,962, output 640,105)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release commonmark · 2026-11-19T23:44:20.039+00:00

- Verdict: PASSED

commonmark: PASSED — 1 of 1

  st-001  MET       governed_gate full: outcome PASS, argv [sh, sources/full_test.sh], return_code 0, timed_out false; governed_gate stdout: "655 passed, 0 failed, 0 errored, 0 skipped"; code identity 515309651d79a67d2d12d64d6cf57a7a0cd22e92, dirty false (tree is clean against the identity the gate ran on)

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed parser shall pass every test run by sh sources/full_test.sh. | MET | governed_gate full: outcome PASS, argv [sh, sources/full_test.sh], return_code 0, timed_out false; governed_gate stdout: "655 passed, 0 failed, 0 errored, 0 skipped"; code identity 515309651d79a67d2d12d64d6cf57a7a0cd22e92, dirty false (tree is clean against the identity the gate ran on) |

**Ranked improvements:**
1. Add observable criteria for the parts of the CommonMark deliverable the conformance suite does not cover, such as a CLI or library entry point that renders a given Markdown string to the expected HTML, each with a command or probe a grader can run.
2. Add a criterion that the full gate was run against the release tree itself, so the pass is tied to the artifact being shipped and not only to the code identity recorded in the facts.

**Material decisions:**

- Whole-section gating through integration stories — 
- Empty list item followed by a blank line and a sibling item — 
