# Evidence: Block 12 · Service (block-12)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 8654
- execution id: 20261119.231828.552Z-1c6f8edb

## Stories built
- Inline links with destination and title parsing, and the look-for-link procedure. (inl-006) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-InlineLinks.md (SP 3919)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/emphasis.py
- commonmark_core/inlines.py
- commonmark_core/linkparse.py
- tests/test_inline_links.py

## Pre-build acceptance observation
- RED: 6b9da328-f3f3-54c5-bb42-423777936f93 (FEATURE-InlineLinks.md)
  intent: A basic inline link with a destination and a double-quoted title renders as an anchor with href and title.
  return code: 1
  stdout:
    Example 484 (lines 7564-7568) Links
    [link](/uri "title")
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/uri" title="title">link</a></p>
    +<p>[link](/uri &quot;title&quot;)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+401 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6b9da328-f3f3-54c5-bb42-423777936f93.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): f3030e49-e063-5817-a764-6d8bfc709582 (FEATURE-InlineLinks.md)
  intent: A destination containing a bare space is not a link, but the same destination in angle brackets is handled by the following example.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: cc752b5d-5834-5957-afe6-09d110592478 (FEATURE-InlineLinks.md)
  intent: A destination in angle brackets may contain a closing parenthesis.
  return code: 1
  stdout:
    Example 494 (lines 7644-7648) Links
    [a](<b)c>)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="b)c">a</a></p>
    +<p>[a](&lt;b)c&gt;)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+359 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cc752b5d-5834-5957-afe6-09d110592478.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c6b3de00-574d-5430-8a7e-2115f0343247 (FEATURE-InlineLinks.md)
  intent: Backslash-escaped parentheses are accepted inside a bare destination.
  return code: 1
  stdout:
    Example 497 (lines 7673-7677) Links
    [link](\(foo\))
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="(foo)">link</a></p>
    +<p>[link]((foo))</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+368 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c6b3de00-574d-5430-8a7e-2115f0343247.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e9a63d2b-431c-5ad3-b96f-f7eca428865d (FEATURE-InlineLinks.md)
  intent: Titles may be delimited by double quotes, single quotes, or parentheses.
  return code: 1
  stdout:
    Example 507 (lines 7776-7784) Links
    [link](/url "title")
    [link](/url 'title')
    [link](/url (title))
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url" title="title">link</a> <a href="/url" title="title">link</a> <a href="/url" title="title">link</a></p>
    +<p>[link](/url &quot;title&quot;) [link](/url 'title') [link](/url (title))</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+567 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e9a63d2b-431c-5ad3-b96f-f7eca428865d.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ddf9afb1-6de7-5d28-9993-830f5c0ea78e (FEATURE-InlineLinks.md)
  intent: Spaces, tabs and one line ending are permitted around the destination and title.
  return code: 1
  stdout:
    Example 512 (lines 7844-7849) Links
    [link](   /uri
      "title"  )
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/uri" title="title">link</a></p>
    +<p>[link]( /uri &quot;title&quot; )</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+411 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ddf9afb1-6de7-5d28-9993-830f5c0ea78e.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5bb25fdc-6449-58f6-9587-d226285e5e65 (FEATURE-InlineLinks.md)
  intent: A backslash-escaped bracket inside link text does not unbalance the link text.
  return code: 1
  stdout:
    Example 517 (lines 7886-7890) Links
    [link \[bar](/uri)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/uri">link [bar</a></p>
    +<p>[link [bar](/uri)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+378 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5bb25fdc-6449-58f6-9587-d226285e5e65.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1432b4c1-558c-5485-af9a-bbb49c706dfb (FEATURE-InlineLinks.md)
  intent: Links cannot contain other links; the inner link wins and the outer brackets stay literal.
  return code: 1
  stdout:
    Example 520 (lines 7911-7915) Links
    [foo [bar](/uri)](/uri)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo <a href="/uri">bar</a>](/uri)</p>
    +<p>[foo [bar](/uri)](/uri)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+394 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1432b4c1-558c-5485-af9a-bbb49c706dfb.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 606d3217-2a2a-5956-ad47-01feab8ac930 (FEATURE-InlineLinks.md)
  intent: Link nesting is prevented through emphasis as well, by deactivating earlier openers after a link forms.
  return code: 1
  stdout:
    Example 521 (lines 7918-7922) Links
    [foo *[bar [baz](/uri)](/uri)*](/uri)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo <em>[bar <a href="/uri">baz</a>](/uri)</em>](/uri)</p>
    +<p>[foo <em>[bar [baz](/uri)](/uri)</em>](/uri)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+450 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "606d3217-2a2a-5956-ad47-01feab8ac930.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0f9f4b1c-3496-57ab-96ab-36045da5d29d (FEATURE-InlineLinks.md)
  intent: Link text grouping takes precedence over emphasis grouping when an emphasis delimiter is inside the brackets.
  return code: 1
  stdout:
    Example 523 (lines 7935-7939) Links
    *[foo*](/uri)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>*<a href="/uri">foo*</a></p>
    +<p><em>[foo</em>](/uri)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+371 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0f9f4b1c-3496-57ab-96ab-36045da5d29d.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4391af63-8070-5dd8-880d-d61e4e60f91c (FEATURE-InlineLinks.md)
  intent: An emphasis opener inside link text pairs with nothing outside the link, and the destination keeps its literal asterisk.
  return code: 1
  stdout:
    Example 524 (lines 7942-7946) Links
    [foo *bar](baz*)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="baz*">foo *bar</a></p>
    +<p>[foo <em>bar](baz</em>)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+380 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4391af63-8070-5dd8-880d-d61e4e60f91c.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): ef05cb2d-830e-5421-80b1-a30180a937ea (FEATURE-InlineLinks.md)
  intent: A code span binds more tightly than link brackets, so a link-looking sequence inside backticks stays code.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: 6b9da328-f3f3-54c5-bb42-423777936f93 (FEATURE-InlineLinks.md)
  intent: A basic inline link with a destination and a double-quoted title renders as an anchor with href and title.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f3030e49-e063-5817-a764-6d8bfc709582 (FEATURE-InlineLinks.md)
  intent: A destination containing a bare space is not a link, but the same destination in angle brackets is handled by the following example.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: cc752b5d-5834-5957-afe6-09d110592478 (FEATURE-InlineLinks.md)
  intent: A destination in angle brackets may contain a closing parenthesis.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: c6b3de00-574d-5430-8a7e-2115f0343247 (FEATURE-InlineLinks.md)
  intent: Backslash-escaped parentheses are accepted inside a bare destination.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e9a63d2b-431c-5ad3-b96f-f7eca428865d (FEATURE-InlineLinks.md)
  intent: Titles may be delimited by double quotes, single quotes, or parentheses.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ddf9afb1-6de7-5d28-9993-830f5c0ea78e (FEATURE-InlineLinks.md)
  intent: Spaces, tabs and one line ending are permitted around the destination and title.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5bb25fdc-6449-58f6-9587-d226285e5e65 (FEATURE-InlineLinks.md)
  intent: A backslash-escaped bracket inside link text does not unbalance the link text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1432b4c1-558c-5485-af9a-bbb49c706dfb (FEATURE-InlineLinks.md)
  intent: Links cannot contain other links; the inner link wins and the outer brackets stay literal.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 606d3217-2a2a-5956-ad47-01feab8ac930 (FEATURE-InlineLinks.md)
  intent: Link nesting is prevented through emphasis as well, by deactivating earlier openers after a link forms.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0f9f4b1c-3496-57ab-96ab-36045da5d29d (FEATURE-InlineLinks.md)
  intent: Link text grouping takes precedence over emphasis grouping when an emphasis delimiter is inside the brackets.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4391af63-8070-5dd8-880d-d61e4e60f91c (FEATURE-InlineLinks.md)
  intent: An emphasis opener inside link text pairs with nothing outside the link, and the destination keeps its literal asterisk.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ef05cb2d-830e-5421-80b1-a30180a937ea (FEATURE-InlineLinks.md)
  intent: A code span binds more tightly than link brackets, so a link-looking sequence inside backticks stays code.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
Baseline is green (988 passed), and the Links spec subset currently fails 67 examples as expected. The `[` and `]` triggers have no handlers yet. I'll add the bracket opener and closer, the inline-link tail parser in `linkparse`, and an `active`/`image` flag on the delimiter entries.Now the inline scanner: the `[` opener, the `]` look-for-link procedure, and link node construction.Running the scoped Links examples, the declared acceptance checks, and the existing unit suite.All 12 declared checks pass, and Links went from 23 to 54 passing. Next I'll confirm the remaining failures are only reference or image forms and not inline-link cases this story should cover.The remaining 36 failures are image examples (519, 522) and reference-link forms (529 onward), which belong to the later Images and Reference Links stories. Now I'll add a unit test file for the new behavior, asserting on returned node structures and HTML.I wrote a few sloppy lines in that file: a dead conditional, a duplicated test, and one wrong end index (the spaces-and-tabs case is 13 characters, not 14). Fixing them before running.New tests pass (55) and the full unit suite is green at 1043. To check for regressions in other spec sections, I'll compare the full spec run against the committed HEAD in a scratch copy.The totals moved from 541 to 580 passing, but Links alone gained 31, so I'll diff the per-example results to rule out a hidden regression elsewhere.That attempt was tangled. I'll use one clean script that runs both launchers on every example and diffs the results.RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/inlines.py
- commonmark_core/linkparse.py
- commonmark_core/emphasis.py
- tests/test_inline_links.py

SUMMARY:
Inline links are implemented. `[` pushes a bracket opener onto the delimiter stack. `]` runs the look-for-link procedure: nearest `[` opener, literal `]` if none, literal `]` and removal if the opener is inactive, otherwise the inline tail is parsed. On success the inlines after the opener are wrapped in a link node after running process emphasis with the opener as `stack_bottom`, and earlier non-image `[` openers are deactivated so links never nest. On failure the opener is removed and `]` is emitted literally. Destinations are percent-encoded when stored, and `href`/`title` are HTML-escaped on render; an empty title is omitted.

- `linkparse.parse_inline_link` parses the `( dest "title" )` tail. Whitespace is spaces, tabs and at most one line ending. An empty destination is allowed when `)` follows directly.
- `emphasis.Delimiter` gained `active` and `image` fields with defaults, so existing emphasis behaviour is unchanged.

Choices I made:
- Reference forms are not attempted. A failed inline tail falls through to literal `]`, with a comment marking where the Reference Links story hooks in.
- The `![` opener is modelled through the `image` flag so the shared procedure is complete, but the `!` trigger is not registered; that belongs to the Images story.

Checks run:
- Declared acceptance checks, `--pattern '^Links$' --number N` for 484, 490, 494, 497, 507, 512, 517, 520, 521, 523, 524, 527: all 12 pass.
- Links section: 54 passed, 36 failed. The failures are image examples 519 and 522 and reference-link forms from 529 onward, which are out of scope for this block.
- Full spec (655 examples), compared per example against the committed HEAD: 0 regressions, 39 newly passing (31 Links, 6 Emphasis, 1 Backslash escapes, 1 Entity references).
- `pytest -q`: 1043 passed, including 55 new tests in `tests/test_inline_links.py`.
- The full conformance suite (`sh sources/full_test.sh`) was not run to a pass, since it cannot pass until the later stories land.

Nothing was committed.
