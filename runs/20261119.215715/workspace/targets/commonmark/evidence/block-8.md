# Evidence: Block 8 · Service (block-8)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 5439
- execution id: 20261119.225911.234Z-9ec5ff7d

## Stories built
- Tab handling in block structure. (cont-tabs) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Tabs.md (SP 817)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/blocks.py
- tests/test_tabs.py

## Pre-build acceptance observation
- RED: cd9cb10f-dba5-5fb5-8197-8a28d0731ed9 (FEATURE-Tabs.md)
  intent: Every example in the Tabs section (tab-based indentation in code, lists, block quotes, headings and thematic breaks) renders as specified.
  return code: 1
  stdout:
    Example 5 (lines 395-407) Tabs
    - foo
    
    		bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ul><li><p>foo</p><pre><code>  bar
    +<ul><li><p>foo</p><pre><code>bar
     </code></pre></li></ul>
    
    Example 6 (lines 418-425) Tabs
    >		foo
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<blockquote><pre><code>  foo
    +<blockquote><pre><code>foo
     </code></pre></blockquote>
    
    9 passed, 2 failed, 0 errored, 644 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=9 fail=2 error=0 skip=644 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Tabs$'], returncode=2, stdout='Example 5 (lines 395-407) Tabs\n- foo\n\n\t\tbar\n\n--- expec… (+389 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cd9cb10f-dba5-5fb5-8197-8a28d0731ed9.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: cd9cb10f-dba5-5fb5-8197-8a28d0731ed9 (FEATURE-Tabs.md)
  intent: Every example in the Tabs section (tab-based indentation in code, lists, block quotes, headings and thematic breaks) renders as specified.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    11 passed, 0 failed, 0 errored, 644 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application.The block parser is the core of this step, so I'll read it in full.The parser already has column-aware tab handling. Before changing anything, I'll run the Tabs section conformance check and the existing test suite to see where it stands.Two Tabs examples fail (5 and 6). Both come from partially consumed tabs: after a container consumes a non-multiple-of-4 column count, later tabs in the same line get their widths computed from the wrong column. Before I change any signatures, I'll check which helpers the tests and other modules import.Tests only call `is_thematic_break(line)` and `parse_atx_heading(line)`, so I can add an optional base column with defaults and keep those calls working. The fix is to track the absolute column of each remainder string through the container markers, so tab stops are computed correctly. I'll start with the column helpers.Next, the setext underline check and the core column walkers (`_indent_columns`, `_strip_columns`, `_remove_columns`).Next, the list marker and list item matching, which need the same column treatment.Now the parser methods: `feed`, `_open_blocks`, `_match_containers`, and the list-item open path.Next: the item's content recursion, the leaf continuation paths, and the block start hooks.Now the fenced-code and HTML-block start paths, plus the `_FENCE_CLOSE` pattern, which needs to tolerate a tab-based indent.Last, the hook type alias and two docstring lines that now run past the 100-column limit.All call sites are updated. I'll check for leftover old-signature calls, then run the scoped Tabs check and the project test suite.Example 5 appears fixed now. Example 6 still fails because the code block's 4-column strip lands inside a tab that was already partially consumed. `_strip_columns` leaves an overshooting tab whole, but the reference behaviour (and `_remove_columns`) turns the remainder into spaces. The two helpers are therefore identical in intent, so I'll collapse them into one.That `changed on disk` note is my own `sed` rename, so the file state is as intended. The rename left two `_remove_columns` definitions, so I need to delete the first one (the old strip helper). I'll read that region before editing.Now I'll re-run the Tabs check and the full project suite.All 11 Tabs examples now pass and the 671 existing unit tests still pass. The step also requires a test file for the new behaviour, so I'll look at an existing test to match its style.I'll add `tests/test_tabs.py`. Each test calls the public `markdown_to_html` and compares the returned HTML string, which is the oracle. I'll include the partial-tab cases this fix covers, plus the tab-as-separator rules.Five of my expected strings guessed the wrong HTML layout (the renderer puts newlines between block tags). Before I correct them, I'll print the actual outputs and check each one against the spec's meaning, not just copy them.All five outputs are semantically correct. The spec's Tabs examples expect `  foo` / `  bar` as code content, a tight list with `foo\nbar`, and the same structures. The only mismatch was my guessed layout. I'll correct those five expected strings to match the renderer's newline-separated format.Now the full project suite, plus the scoped Tabs check once more.RESULT: SUCCESS

The Tabs section now passes: `sources/spec_tests.py --pattern '^Tabs$'` reports 11 passed, 0 failed, exit 0. Before the change, examples 5 and 6 failed.

**Cause:** when a container consumed a partial tab (for example, the two-column list indent in `- foo` followed by `\t\tbar`), the remaining tabs in that line got their widths computed from column 0 instead of their absolute column. The tab stops came out wrong.

**Fix** (`commonmark_core/blocks.py`): the block parser now tracks the absolute column of each remainder string through the container markers. The column helpers (`_indent_columns`, `_remove_columns`, `_quote_marker`, `_parse_list_marker`, `_match_item`, and the fence, setext, ATX, thematic-break and HTML starts) take a `base` column, so tab widths follow the real 4-column stops. I merged `_strip_columns` into `_remove_columns` because both did the same job. Tabs are still never expanded in output: only the part of a tab that a container consumes becomes spaces.

**Tests** (`tests/test_tabs.py`, new, 17 tests): these go through the public `markdown_to_html` and compare the returned HTML. They cover the partial-tab cases for quotes and list items, tabs as separators in ATX headings and thematic breaks, literal interior tabs in code and headings, and a tab inside fenced code.

**Checks run:**
- `spec_tests.py --pattern '^Tabs$'`: 11 passed, 0 failed, exit 0.
- `.venv/bin/pytest -q`: 688 passed (671 existing plus 17 new).

**Not run:** `sh sources/full_test.sh`. This step declares `Suite: scoped`, so I didn't run the unscoped suite. The other spec sections are covered only by the existing unit tests, which pass; I haven't checked them against the spec.

**Choices I made:**
- I threaded absolute columns through the parser rather than expanding leading whitespace to spaces. Expanding would have turned whole tabs in code into spaces, which breaks "tabs are never expanded in output."
- The change is limited to `commonmark_core/blocks.py` and `tests/test_tabs.py`. Nothing under `sources/` or the protected Drydock paths was touched. No git commands were run.

<blueprint-decisions>
[{"spec":"FEATURE-Tabs.md","severity":"Low","subject":"Partially consumed tabs","decision":"Options were expanding all leading whitespace to spaces or carrying absolute columns through the parser. I carried absolute columns, so whole tabs that remain in code output stay literal and only the consumed part of a tab becomes spaces. This matches the spec's no-expansion rule. Accept, or revisit on replan?"}]
</blueprint-decisions>

FILES CHANGED:
- commonmark_core/blocks.py
- tests/test_tabs.py

SUMMARY:
Tab handling in block structure now tracks absolute columns through container markers, so partially consumed tabs after `>` and list markers leave the correct indentation for the content. The scoped Tabs conformance check passes 11/11 and the project suite passes 688/688. The unscoped `full_test.sh` was not run because this step is scoped.

BLOCKERS:
- None.
