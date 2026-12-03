# Evidence: Block 10 · Service (block-10)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 19553
- execution id: 20261119.230658.716Z-e6881edf

## Stories built
- Code spans. (inl-004) [story]
- Autolinks. (inl-009) [story]
- Raw inline HTML. (inl-010) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-CodeSpans.md (SP 4746)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)
- implements: FEATURE-Autolinks.md (SP 4793)
- implements: FEATURE-RawHtml.md (SP 5120)

## Build directory changes
- commonmark_core/autolinks.py
- commonmark_core/codespans.py
- commonmark_core/inlines.py
- commonmark_core/rawhtml.py
- commonmark_core/textutil.py
- tests/test_autolinks.py
- tests/test_code_spans.py
- tests/test_raw_html.py
- tests/test_textutil.py

## Pre-build acceptance observation
- RED: ff332231-f3b5-5657-aacc-c40bfbd10ec0 (FEATURE-Autolinks.md)
  intent: A simple http URI autolink becomes a link whose text is the URI (spec example 596).
  return code: 1
  stdout:
    Example 596 (lines 8805-8809) Autolinks
    <http://foo.bar.baz>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="http://foo.bar.baz">http://foo.bar.baz</a></p>
    +<p>&lt;http://foo.bar.baz&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '596'], returncode=1, stdout='Example 596 (lines 8805-8809… (+242 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ff332231-f3b5-5657-aacc-c40bfbd10ec0.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 952a2027-fd0e-5c10-ac09-c27f46ba389c (FEATURE-Autolinks.md)
  intent: Ampersands in an autolink are escaped in both href and text (spec example 597).
  return code: 1
  stdout:
    Example 597 (lines 8812-8816) Autolinks
    <https://foo.bar.baz/test?q=hello&id=22&boolean>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="https://foo.bar.baz/test?q=hello&amp;id=22&amp;boolean">https://foo.bar.baz/test?q=hello&amp;id=22&amp;boolean</a></p>
    +<p>&lt;https://foo.bar.baz/test?q=hello&amp;id=22&amp;boolean&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '597'], returncode=1, stdout='Example 597 (lines 8812-8816… (+378 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "952a2027-fd0e-5c10-ac09-c27f46ba389c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: fb0c75b5-eba7-5fd9-ae83-452e03f29db5 (FEATURE-Autolinks.md)
  intent: An irc scheme autolink with a port is accepted (spec example 598).
  return code: 1
  stdout:
    Example 598 (lines 8819-8823) Autolinks
    <irc://foo.bar:2233/baz>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="irc://foo.bar:2233/baz">irc://foo.bar:2233/baz</a></p>
    +<p>&lt;irc://foo.bar:2233/baz&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '598'], returncode=1, stdout='Example 598 (lines 8819-8823… (+258 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "fb0c75b5-eba7-5fd9-ae83-452e03f29db5.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4e6a3f81-53f0-532a-a825-f8f5ebffda1a (FEATURE-Autolinks.md)
  intent: An uppercase scheme is accepted and its case preserved (spec example 599).
  return code: 1
  stdout:
    Example 599 (lines 8828-8832) Autolinks
    <MAILTO:FOO@BAR.BAZ>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="MAILTO:FOO@BAR.BAZ">MAILTO:FOO@BAR.BAZ</a></p>
    +<p>&lt;MAILTO:FOO@BAR.BAZ&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '599'], returncode=1, stdout='Example 599 (lines 8828-8832… (+242 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4e6a3f81-53f0-532a-a825-f8f5ebffda1a.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 14dfbdac-27b3-53b2-ae37-3e6b68715bc0 (FEATURE-Autolinks.md)
  intent: A scheme containing plus signs is accepted (spec example 600).
  return code: 1
  stdout:
    Example 600 (lines 8840-8844) Autolinks
    <a+b+c:d>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="a+b+c:d">a+b+c:d</a></p>
    +<p>&lt;a+b+c:d&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '600'], returncode=1, stdout='Example 600 (lines 8840-8844… (+198 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "14dfbdac-27b3-53b2-ae37-3e6b68715bc0.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1ff6a629-9ad3-58b1-be9f-674fbdfce81e (FEATURE-Autolinks.md)
  intent: A made-up scheme with a comma in the rest of the URI is accepted (spec example 601).
  return code: 1
  stdout:
    Example 601 (lines 8847-8851) Autolinks
    <made-up-scheme://foo,bar>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="made-up-scheme://foo,bar">made-up-scheme://foo,bar</a></p>
    +<p>&lt;made-up-scheme://foo,bar&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '601'], returncode=1, stdout='Example 601 (lines 8847-8851… (+266 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1ff6a629-9ad3-58b1-be9f-674fbdfce81e.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 32c008e2-b43d-5e83-8ffc-3b3d084ddf06 (FEATURE-Autolinks.md)
  intent: A URI with dots as its path is accepted (spec example 602).
  return code: 1
  stdout:
    Example 602 (lines 8854-8858) Autolinks
    <https://../>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="https://../">https://../</a></p>
    +<p>&lt;https://../&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '602'], returncode=1, stdout='Example 602 (lines 8854-8858… (+214 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "32c008e2-b43d-5e83-8ffc-3b3d084ddf06.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7b59490b-70a6-5631-9419-d1eb4563b129 (FEATURE-Autolinks.md)
  intent: A scheme followed by a host and port without slashes is accepted (spec example 603).
  return code: 1
  stdout:
    Example 603 (lines 8861-8865) Autolinks
    <localhost:5001/foo>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="localhost:5001/foo">localhost:5001/foo</a></p>
    +<p>&lt;localhost:5001/foo&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '603'], returncode=1, stdout='Example 603 (lines 8861-8865… (+242 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7b59490b-70a6-5631-9419-d1eb4563b129.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): a39066bd-922c-53c5-9968-2ca3ba7cff33 (FEATURE-Autolinks.md)
  intent: A URI containing a space is not an autolink (spec example 604).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 65a2cc05-fb52-59d9-872f-03189e4beb03 (FEATURE-Autolinks.md)
  intent: Backslashes inside an autolink are literal and percent-encoded in the href (spec example 605).
  return code: 1
  stdout:
    Example 605 (lines 8879-8883) Autolinks
    <https://example.com/\[\>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="https://example.com/%5C%5B%5C">https://example.com/\[\</a></p>
    +<p>&lt;https://example.com/[&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '605'], returncode=1, stdout='Example 605 (lines 8879-8883… (+270 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "65a2cc05-fb52-59d9-872f-03189e4beb03.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f33639d8-c6b2-5bcc-8c08-5b640a2460ca (FEATURE-Autolinks.md)
  intent: An email autolink gets a mailto href (spec example 606).
  return code: 1
  stdout:
    Example 606 (lines 8901-8905) Autolinks
    <foo@bar.example.com>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="mailto:foo@bar.example.com">foo@bar.example.com</a></p>
    +<p>&lt;foo@bar.example.com&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '606'], returncode=1, stdout='Example 606 (lines 8901-8905… (+253 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f33639d8-c6b2-5bcc-8c08-5b640a2460ca.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6971a07a-274e-50ca-92f5-f7302b1b57ab (FEATURE-Autolinks.md)
  intent: An email address with a plus sign and mixed case is accepted (spec example 607).
  return code: 1
  stdout:
    Example 607 (lines 8908-8912) Autolinks
    <foo+special@Bar.baz-bar0.com>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="mailto:foo+special@Bar.baz-bar0.com">foo+special@Bar.baz-bar0.com</a></p>
    +<p>&lt;foo+special@Bar.baz-bar0.com&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Autolinks', '--number', '607'], returncode=1, stdout='Example 607 (lines 8908-8912… (+289 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6971a07a-274e-50ca-92f5-f7302b1b57ab.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 3fcb5c97-9cdc-5ae2-bdf5-48195204580e (FEATURE-Autolinks.md)
  intent: Backslash escapes do not work inside email autolinks, so the angle brackets are plain text (spec example 608).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 543a0637-bc46-51b6-9a02-daf9fa0a49b1 (FEATURE-Autolinks.md)
  intent: Empty angle brackets are not an autolink (spec example 609).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 403d31ef-7640-5bc8-bb0e-36a32d51ab33 (FEATURE-Autolinks.md)
  intent: Spaces inside the brackets prevent an autolink (spec example 610).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): f863c6c9-feee-53ae-b14a-f1636e3f0f2e (FEATURE-Autolinks.md)
  intent: A one-letter scheme is too short to be an autolink (spec example 611).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 57222fd5-fcd0-5da6-b258-077a9b903744 (FEATURE-Autolinks.md)
  intent: A bare dotted name without a scheme or at-sign is not an autolink (spec example 612).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 19f1371c-6cff-59d5-8d2b-6552d9123066 (FEATURE-Autolinks.md)
  intent: A URL without angle brackets is not linked (spec example 613).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 4b39dab0-2b86-5d33-b696-7318e8f2e1a1 (FEATURE-Autolinks.md)
  intent: An email address without angle brackets is not linked (spec example 614).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: d5d3dddb-c598-55f9-a366-724705863053 (FEATURE-CodeSpans.md)
  intent: A simple code span renders as code (spec example 330).
  return code: 1
  stdout:
    Example 330 (lines 5908-5912) Code spans
    `foo`
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo</code></p>
    +<p>`foo`</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '330'], returncode=1, stdout='Example 330 (lines 5908-591… (+173 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d5d3dddb-c598-55f9-a366-724705863053.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9c42ef44-0422-5422-96df-4bcb873c9bd5 (FEATURE-CodeSpans.md)
  intent: Double-backtick delimiters allow a literal backtick, and one space is stripped from each side (spec example 331).
  return code: 1
  stdout:
    Example 331 (lines 5919-5923) Code spans
    `` foo ` bar ``
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo ` bar</code></p>
    +<p>`` foo ` bar ``</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '331'], returncode=1, stdout='Example 331 (lines 5919-592… (+199 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9c42ef44-0422-5422-96df-4bcb873c9bd5.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c27e3245-642a-5821-99c8-d078f354d5da (FEATURE-CodeSpans.md)
  intent: Stripping the surrounding spaces lets a span contain only backticks (spec example 332).
  return code: 1
  stdout:
    Example 332 (lines 5929-5933) Code spans
    ` `` `
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>``</code></p>
    +<p>` `` `</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '332'], returncode=1, stdout='Example 332 (lines 5929-593… (+174 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c27e3245-642a-5821-99c8-d078f354d5da.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0b993da6-9a4e-5c97-a4d5-4bbaca0c2624 (FEATURE-CodeSpans.md)
  intent: Only one space is stripped from each side of a code span (spec example 333).
  return code: 1
  stdout:
    Example 333 (lines 5937-5941) Code spans
    `  ``  `
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code> `` </code></p>
    +<p>` `` `</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '333'], returncode=1, stdout='Example 333 (lines 5937-594… (+178 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0b993da6-9a4e-5c97-a4d5-4bbaca0c2624.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7c3b1ef1-c07b-5158-8bba-8da25eb66861 (FEATURE-CodeSpans.md)
  intent: Stripping only happens when a space is on both sides (spec example 334).
  return code: 1
  stdout:
    Example 334 (lines 5946-5950) Code spans
    ` a`
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code> a</code></p>
    +<p>` a`</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '334'], returncode=1, stdout='Example 334 (lines 5946-595… (+170 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7c3b1ef1-c07b-5158-8bba-8da25eb66861.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7dc40905-99d6-542c-a7f7-3fd49bbbb1d9 (FEATURE-CodeSpans.md)
  intent: Only the space character is stripped, not other Unicode whitespace (spec example 335).
  return code: 1
  stdout:
    Example 335 (lines 5955-5959) Code spans
    ` b `
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code> b </code></p>
    +<p>` b `</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '335'], returncode=1, stdout='Example 335 (lines 5955-595… (+179 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7dc40905-99d6-542c-a7f7-3fd49bbbb1d9.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 69d5b047-e78e-507c-8b0e-74bdd6db2d06 (FEATURE-CodeSpans.md)
  intent: A code span made entirely of spaces is not stripped (spec example 336).
  return code: 1
  stdout:
    Example 336 (lines 5963-5969) Code spans
    ` `
    `  `
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code> </code> <code> </code></p>
    +<p>` ` ` `</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '336'], returncode=1, stdout='Example 336 (lines 5963-596… (+195 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "69d5b047-e78e-507c-8b0e-74bdd6db2d06.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e5821fee-5b1e-53a2-932e-22e790fd69c8 (FEATURE-CodeSpans.md)
  intent: Line endings inside a code span are treated as spaces (spec example 337).
  return code: 1
  stdout:
    Example 337 (lines 5974-5982) Code spans
    ``
    foo
    bar  
    baz
    ``
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo bar baz</code></p>
    +<p>`` foo bar baz ``</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '337'], returncode=1, stdout='Example 337 (lines 5974-598… (+211 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e5821fee-5b1e-53a2-932e-22e790fd69c8.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 437bc3b0-9f89-5caf-a128-515f4d414f15 (FEATURE-CodeSpans.md)
  intent: A trailing space before the closing line is kept when only one side has a space (spec example 338).
  return code: 1
  stdout:
    Example 338 (lines 5984-5990) Code spans
    ``
    foo 
    ``
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo </code></p>
    +<p>`` foo ``</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '338'], returncode=1, stdout='Example 338 (lines 5984-599… (+185 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "437bc3b0-9f89-5caf-a128-515f4d414f15.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 23e0a0a7-1ce8-5e22-9d60-25a06292fef3 (FEATURE-CodeSpans.md)
  intent: Interior spaces in a code span are not collapsed (spec example 339).
  return code: 1
  stdout:
    Example 339 (lines 5995-6000) Code spans
    `foo   bar 
    baz`
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo bar baz</code></p>
    +<p>`foo bar baz`</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '339'], returncode=1, stdout='Example 339 (lines 5995-600… (+201 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "23e0a0a7-1ce8-5e22-9d60-25a06292fef3.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ae69e693-9f34-5547-af70-8aadc9930c06 (FEATURE-CodeSpans.md)
  intent: Backslashes are literal inside a code span, so a backslash before a backtick does not escape it (spec example 340).
  return code: 1
  stdout:
    Example 340 (lines 6012-6016) Code spans
    `foo\`bar`
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo\</code>bar`</p>
    +<p>`foo`bar`</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '340'], returncode=1, stdout='Example 340 (lines 6012-601… (+189 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ae69e693-9f34-5547-af70-8aadc9930c06.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a2f8e791-52e7-53b4-92d5-b786f3285b34 (FEATURE-CodeSpans.md)
  intent: A longer delimiter lets the content contain a shorter backtick string (spec example 341).
  return code: 1
  stdout:
    Example 341 (lines 6023-6027) Code spans
    ``foo`bar``
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo`bar</code></p>
    +<p>``foo`bar``</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '341'], returncode=1, stdout='Example 341 (lines 6023-602… (+189 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a2f8e791-52e7-53b4-92d5-b786f3285b34.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 29504de9-249b-5006-8ae6-91b665f6a9ad (FEATURE-CodeSpans.md)
  intent: A single-backtick span may contain a double-backtick string (spec example 342).
  return code: 1
  stdout:
    Example 342 (lines 6029-6033) Code spans
    ` foo `` bar `
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><code>foo `` bar</code></p>
    +<p>` foo `` bar `</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '342'], returncode=1, stdout='Example 342 (lines 6029-603… (+198 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "29504de9-249b-5006-8ae6-91b665f6a9ad.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 46ba6782-1102-5879-abae-4ce248f5a90b (FEATURE-CodeSpans.md)
  intent: Code span backticks take precedence over an emphasis marker inside the span (spec example 343).
  return code: 1
  stdout:
    Example 343 (lines 6041-6045) Code spans
    *foo`*`
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>*foo<code>*</code></p>
    +<p>*foo`*`</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '343'], returncode=1, stdout='Example 343 (lines 6041-604… (+179 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "46ba6782-1102-5879-abae-4ce248f5a90b.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 59744e57-e6d4-5573-9daf-b0c54ccdc3ff (FEATURE-CodeSpans.md)
  intent: A code span swallows what would otherwise be link text brackets and destination (spec example 344).
  return code: 1
  stdout:
    Example 344 (lines 6050-6054) Code spans
    [not a `link](/foo`)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[not a <code>link](/foo</code>)</p>
    +<p>[not a `link](/foo`)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '344'], returncode=1, stdout='Example 344 (lines 6050-605… (+218 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "59744e57-e6d4-5573-9daf-b0c54ccdc3ff.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 4cde857a-cf8f-59d6-a6f1-551a5fce0289 (FEATURE-CodeSpans.md)
  intent: An opening backtick string with no equal-length closer is literal text (spec example 349).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): d8d049db-b482-52f5-95b7-4a02dce2785b (FEATURE-CodeSpans.md)
  intent: A lone backtick with no closer stays literal (spec example 350).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 0b9320dd-419a-5bac-a4b3-e7bf52ef8e6c (FEATURE-CodeSpans.md)
  intent: Opening and closing backtick strings must be equal in length, so a single backtick stays literal before a double-backtick span (spec example 351).
  return code: 1
  stdout:
    Example 351 (lines 6113-6117) Code spans
    `foo``bar``
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>`foo<code>bar</code></p>
    +<p>`foo``bar``</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Code spans', '--number', '351'], returncode=1, stdout='Example 351 (lines 6113-611… (+189 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0b9320dd-419a-5bac-a4b3-e7bf52ef8e6c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b68129c5-e183-5ffe-812a-75263d0dc356 (FEATURE-RawHtml.md)
  intent: Simple open tags are passed through as raw HTML (spec example 615).
  return code: 1
  stdout:
    Example 615 (lines 9041-9045) Raw HTML
    <a><bab><c2c>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a><bab><c2c></p>
    +<p>&lt;a&gt;&lt;bab&gt;&lt;c2c&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '615'], returncode=1, stdout='Example 615 (lines 9041-9045)… (+200 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b68129c5-e183-5ffe-812a-75263d0dc356.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 64e45afd-70cb-5093-9972-e297f5436f4c (FEATURE-RawHtml.md)
  intent: Self-closing tags are recognized (spec example 616).
  return code: 1
  stdout:
    Example 616 (lines 9050-9054) Raw HTML
    <a/><b2/>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a><b2></p>
    +<p>&lt;a/&gt;&lt;b2/&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '616'], returncode=1, stdout='Example 616 (lines 9050-9054)… (+180 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "64e45afd-70cb-5093-9972-e297f5436f4c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 439d174d-ac72-5de0-8225-f7c6fd5a8ab3 (FEATURE-RawHtml.md)
  intent: Whitespace, including a line ending, is allowed inside tags (spec example 617).
  return code: 1
  stdout:
    Example 617 (lines 9059-9065) Raw HTML
    <a  /><b2
    data="foo" >
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a><b2 data="foo"></p>
    +<p>&lt;a /&gt;&lt;b2 data=&quot;foo&quot; &gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '617'], returncode=1, stdout='Example 617 (lines 9059-9065)… (+227 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "439d174d-ac72-5de0-8225-f7c6fd5a8ab3.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b460be1f-e96b-59f5-84c7-218c320b5d81 (FEATURE-RawHtml.md)
  intent: Tags with quoted and unquoted attributes across a line ending are recognized (spec example 618).
  return code: 1
  stdout:
    Example 618 (lines 9070-9076) Raw HTML
    <a foo="bar" bam = 'baz <em>"</em>'
    _boolean zoop:33=zoop:33 />
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a 'baz <em bam="" foo="bar">"</em>' _boolean zoop:33=zoop:33 /></p>
    +<p>&lt;a foo=&quot;bar&quot; bam = 'baz &lt;em&gt;&quot;&lt;/em&gt;' _boolean zoop:33=zoop:33 /&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '618'], returncode=1, stdout='Example 618 (lines 9070-9076)… (+373 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b460be1f-e96b-59f5-84c7-218c320b5d81.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b5e8908b-d6df-5c65-bd3e-010c0427084f (FEATURE-RawHtml.md)
  intent: Custom tag names with hyphens are accepted (spec example 619).
  return code: 1
  stdout:
    Example 619 (lines 9081-9085) Raw HTML
    Foo <responsive-image src="foo.jpg" />
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>Foo <responsive-image src="foo.jpg"></p>
    +<p>Foo &lt;responsive-image src=&quot;foo.jpg&quot; /&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '619'], returncode=1, stdout='Example 619 (lines 9081-9085)… (+271 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b5e8908b-d6df-5c65-bd3e-010c0427084f.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 32f9826d-f524-59c2-b514-bd26418c1e53 (FEATURE-RawHtml.md)
  intent: Tag names must start with a letter, so numeric or underscore names stay text (spec example 620).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 72ffa863-3914-5392-a7e0-97669a6ce94a (FEATURE-RawHtml.md)
  intent: An illegal attribute name makes the tag text, not HTML (spec example 621).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): cc4c5fea-1679-5750-bb2e-028cfd644812 (FEATURE-RawHtml.md)
  intent: Illegal attribute values make tags text (spec example 622).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): d15f7364-a3db-5141-9b0e-c9f3124c63ec (FEATURE-RawHtml.md)
  intent: Illegal whitespace in tags makes them text (spec example 623).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 35be017d-a2b0-5cd6-84e3-bbe3146445b9 (FEATURE-RawHtml.md)
  intent: Missing whitespace between attributes makes the tag text (spec example 624).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 49db2860-b52a-5204-83b1-7a9701cadd4c (FEATURE-RawHtml.md)
  intent: Closing tags are recognized, including trailing whitespace before the bracket (spec example 625).
  return code: 1
  stdout:
    Example 625 (lines 9141-9145) Raw HTML
    </a></foo >
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p></a></foo></p>
    +<p>&lt;/a&gt;&lt;/foo &gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '625'], returncode=1, stdout='Example 625 (lines 9141-9145)… (+187 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "49db2860-b52a-5204-83b1-7a9701cadd4c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): b1a064ec-1bf0-515f-b995-8f344530080f (FEATURE-RawHtml.md)
  intent: A closing tag with attributes is not valid HTML and stays text (spec example 626).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 2e09ca64-8188-5473-941c-21cba6f0187d (FEATURE-RawHtml.md)
  intent: A comment containing hyphens and a line ending is passed through (spec example 627).
  return code: 1
  stdout:
    Example 627 (lines 9159-9165) Raw HTML
    foo <!-- this is a --
    comment - with hyphens -->
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1 @@
    -<p>foo <!-- this is a --
    -comment - with hyphens --></p>
    +<p>foo &lt;!-- this is a -- comment - with hyphens --&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '627'], returncode=1, stdout='Example 627 (lines 9159-9165)… (+298 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2e09ca64-8188-5473-941c-21cba6f0187d.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6ba8bfaf-6081-5628-b4b0-6404b46c0353 (FEATURE-RawHtml.md)
  intent: The short comment forms are recognized and the trailing text is escaped (spec example 628).
  return code: 1
  stdout:
    Example 628 (lines 9167-9174) Raw HTML
    foo <!--> foo -->
    
    foo <!---> foo -->
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <!----> foo --&gt;</p><p>foo <!----> foo --&gt;</p>
    +<p>foo &lt;!--&gt; foo --&gt;</p><p>foo &lt;!---&gt; foo --&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '628'], returncode=1, stdout='Example 628 (lines 9167-9174)… (+293 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6ba8bfaf-6081-5628-b4b0-6404b46c0353.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 831e47d3-bd66-5ac6-ab1f-bdc0c6a6c718 (FEATURE-RawHtml.md)
  intent: A processing instruction is passed through (spec example 629).
  return code: 1
  stdout:
    Example 629 (lines 9179-9183) Raw HTML
    foo <?php echo $a; ?>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <?php echo $a; ?></p>
    +<p>foo &lt;?php echo $a; ?&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '629'], returncode=1, stdout='Example 629 (lines 9179-9183)… (+212 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "831e47d3-bd66-5ac6-ab1f-bdc0c6a6c718.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2ab0cdcb-21a8-5aab-901d-879eec201b44 (FEATURE-RawHtml.md)
  intent: A declaration is passed through (spec example 630).
  return code: 1
  stdout:
    Example 630 (lines 9188-9192) Raw HTML
    foo <!ELEMENT br EMPTY>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <!--ELEMENT br EMPTY--></p>
    +<p>foo &lt;!ELEMENT br EMPTY&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '630'], returncode=1, stdout='Example 630 (lines 9188-9192)… (+222 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2ab0cdcb-21a8-5aab-901d-879eec201b44.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 14cec837-1ca9-54e0-a830-dedf48c71ed7 (FEATURE-RawHtml.md)
  intent: A CDATA section is passed through (spec example 631).
  return code: 1
  stdout:
    Example 631 (lines 9197-9201) Raw HTML
    foo <![CDATA[>&<]]>
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <![CDATA[>&<]]></p>
    +<p>foo &lt;![CDATA[&gt;&amp;&lt;]]&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '631'], returncode=1, stdout='Example 631 (lines 9197-9201)… (+216 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "14cec837-1ca9-54e0-a830-dedf48c71ed7.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 58d237cf-6537-591b-b2c4-25bd31e457f4 (FEATURE-RawHtml.md)
  intent: Entity references inside an HTML attribute are preserved verbatim (spec example 632).
  return code: 1
  stdout:
    Example 632 (lines 9207-9211) Raw HTML
    foo <a href="&ouml;">
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <a href="ö"></p>
    +<p>foo &lt;a href=&quot;ö&quot;&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '632'], returncode=1, stdout='Example 632 (lines 9207-9211)… (+212 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "58d237cf-6537-591b-b2c4-25bd31e457f4.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1e5719aa-2160-5530-930d-f48473498c21 (FEATURE-RawHtml.md)
  intent: Backslash escapes do not apply inside HTML attributes (spec example 633).
  return code: 1
  stdout:
    Example 633 (lines 9216-9220) Raw HTML
    foo <a href="\*">
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <a href="\*"></p>
    +<p>foo &lt;a href=&quot;*&quot;&gt;</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Raw HTML', '--number', '633'], returncode=1, stdout='Example 633 (lines 9216-9220)… (+211 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1e5719aa-2160-5530-930d-f48473498c21.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 5e7fb64e-9e1e-5537-bab9-093c367fc1f4 (FEATURE-RawHtml.md)
  intent: A backslash cannot escape the closing quote of an attribute value, so the tag is text (spec example 634).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: ff332231-f3b5-5657-aacc-c40bfbd10ec0 (FEATURE-Autolinks.md)
  intent: A simple http URI autolink becomes a link whose text is the URI (spec example 596).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 952a2027-fd0e-5c10-ac09-c27f46ba389c (FEATURE-Autolinks.md)
  intent: Ampersands in an autolink are escaped in both href and text (spec example 597).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: fb0c75b5-eba7-5fd9-ae83-452e03f29db5 (FEATURE-Autolinks.md)
  intent: An irc scheme autolink with a port is accepted (spec example 598).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4e6a3f81-53f0-532a-a825-f8f5ebffda1a (FEATURE-Autolinks.md)
  intent: An uppercase scheme is accepted and its case preserved (spec example 599).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 14dfbdac-27b3-53b2-ae37-3e6b68715bc0 (FEATURE-Autolinks.md)
  intent: A scheme containing plus signs is accepted (spec example 600).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1ff6a629-9ad3-58b1-be9f-674fbdfce81e (FEATURE-Autolinks.md)
  intent: A made-up scheme with a comma in the rest of the URI is accepted (spec example 601).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 32c008e2-b43d-5e83-8ffc-3b3d084ddf06 (FEATURE-Autolinks.md)
  intent: A URI with dots as its path is accepted (spec example 602).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7b59490b-70a6-5631-9419-d1eb4563b129 (FEATURE-Autolinks.md)
  intent: A scheme followed by a host and port without slashes is accepted (spec example 603).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a39066bd-922c-53c5-9968-2ca3ba7cff33 (FEATURE-Autolinks.md)
  intent: A URI containing a space is not an autolink (spec example 604).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 65a2cc05-fb52-59d9-872f-03189e4beb03 (FEATURE-Autolinks.md)
  intent: Backslashes inside an autolink are literal and percent-encoded in the href (spec example 605).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f33639d8-c6b2-5bcc-8c08-5b640a2460ca (FEATURE-Autolinks.md)
  intent: An email autolink gets a mailto href (spec example 606).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 6971a07a-274e-50ca-92f5-f7302b1b57ab (FEATURE-Autolinks.md)
  intent: An email address with a plus sign and mixed case is accepted (spec example 607).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3fcb5c97-9cdc-5ae2-bdf5-48195204580e (FEATURE-Autolinks.md)
  intent: Backslash escapes do not work inside email autolinks, so the angle brackets are plain text (spec example 608).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 543a0637-bc46-51b6-9a02-daf9fa0a49b1 (FEATURE-Autolinks.md)
  intent: Empty angle brackets are not an autolink (spec example 609).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 403d31ef-7640-5bc8-bb0e-36a32d51ab33 (FEATURE-Autolinks.md)
  intent: Spaces inside the brackets prevent an autolink (spec example 610).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f863c6c9-feee-53ae-b14a-f1636e3f0f2e (FEATURE-Autolinks.md)
  intent: A one-letter scheme is too short to be an autolink (spec example 611).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 57222fd5-fcd0-5da6-b258-077a9b903744 (FEATURE-Autolinks.md)
  intent: A bare dotted name without a scheme or at-sign is not an autolink (spec example 612).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 19f1371c-6cff-59d5-8d2b-6552d9123066 (FEATURE-Autolinks.md)
  intent: A URL without angle brackets is not linked (spec example 613).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4b39dab0-2b86-5d33-b696-7318e8f2e1a1 (FEATURE-Autolinks.md)
  intent: An email address without angle brackets is not linked (spec example 614).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d5d3dddb-c598-55f9-a366-724705863053 (FEATURE-CodeSpans.md)
  intent: A simple code span renders as code (spec example 330).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9c42ef44-0422-5422-96df-4bcb873c9bd5 (FEATURE-CodeSpans.md)
  intent: Double-backtick delimiters allow a literal backtick, and one space is stripped from each side (spec example 331).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: c27e3245-642a-5821-99c8-d078f354d5da (FEATURE-CodeSpans.md)
  intent: Stripping the surrounding spaces lets a span contain only backticks (spec example 332).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0b993da6-9a4e-5c97-a4d5-4bbaca0c2624 (FEATURE-CodeSpans.md)
  intent: Only one space is stripped from each side of a code span (spec example 333).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7c3b1ef1-c07b-5158-8bba-8da25eb66861 (FEATURE-CodeSpans.md)
  intent: Stripping only happens when a space is on both sides (spec example 334).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7dc40905-99d6-542c-a7f7-3fd49bbbb1d9 (FEATURE-CodeSpans.md)
  intent: Only the space character is stripped, not other Unicode whitespace (spec example 335).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 69d5b047-e78e-507c-8b0e-74bdd6db2d06 (FEATURE-CodeSpans.md)
  intent: A code span made entirely of spaces is not stripped (spec example 336).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e5821fee-5b1e-53a2-932e-22e790fd69c8 (FEATURE-CodeSpans.md)
  intent: Line endings inside a code span are treated as spaces (spec example 337).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 437bc3b0-9f89-5caf-a128-515f4d414f15 (FEATURE-CodeSpans.md)
  intent: A trailing space before the closing line is kept when only one side has a space (spec example 338).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 23e0a0a7-1ce8-5e22-9d60-25a06292fef3 (FEATURE-CodeSpans.md)
  intent: Interior spaces in a code span are not collapsed (spec example 339).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ae69e693-9f34-5547-af70-8aadc9930c06 (FEATURE-CodeSpans.md)
  intent: Backslashes are literal inside a code span, so a backslash before a backtick does not escape it (spec example 340).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a2f8e791-52e7-53b4-92d5-b786f3285b34 (FEATURE-CodeSpans.md)
  intent: A longer delimiter lets the content contain a shorter backtick string (spec example 341).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 29504de9-249b-5006-8ae6-91b665f6a9ad (FEATURE-CodeSpans.md)
  intent: A single-backtick span may contain a double-backtick string (spec example 342).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 46ba6782-1102-5879-abae-4ce248f5a90b (FEATURE-CodeSpans.md)
  intent: Code span backticks take precedence over an emphasis marker inside the span (spec example 343).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 59744e57-e6d4-5573-9daf-b0c54ccdc3ff (FEATURE-CodeSpans.md)
  intent: A code span swallows what would otherwise be link text brackets and destination (spec example 344).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4cde857a-cf8f-59d6-a6f1-551a5fce0289 (FEATURE-CodeSpans.md)
  intent: An opening backtick string with no equal-length closer is literal text (spec example 349).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d8d049db-b482-52f5-95b7-4a02dce2785b (FEATURE-CodeSpans.md)
  intent: A lone backtick with no closer stays literal (spec example 350).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0b9320dd-419a-5bac-a4b3-e7bf52ef8e6c (FEATURE-CodeSpans.md)
  intent: Opening and closing backtick strings must be equal in length, so a single backtick stays literal before a double-backtick span (spec example 351).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b68129c5-e183-5ffe-812a-75263d0dc356 (FEATURE-RawHtml.md)
  intent: Simple open tags are passed through as raw HTML (spec example 615).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 64e45afd-70cb-5093-9972-e297f5436f4c (FEATURE-RawHtml.md)
  intent: Self-closing tags are recognized (spec example 616).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 439d174d-ac72-5de0-8225-f7c6fd5a8ab3 (FEATURE-RawHtml.md)
  intent: Whitespace, including a line ending, is allowed inside tags (spec example 617).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b460be1f-e96b-59f5-84c7-218c320b5d81 (FEATURE-RawHtml.md)
  intent: Tags with quoted and unquoted attributes across a line ending are recognized (spec example 618).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b5e8908b-d6df-5c65-bd3e-010c0427084f (FEATURE-RawHtml.md)
  intent: Custom tag names with hyphens are accepted (spec example 619).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 32f9826d-f524-59c2-b514-bd26418c1e53 (FEATURE-RawHtml.md)
  intent: Tag names must start with a letter, so numeric or underscore names stay text (spec example 620).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 72ffa863-3914-5392-a7e0-97669a6ce94a (FEATURE-RawHtml.md)
  intent: An illegal attribute name makes the tag text, not HTML (spec example 621).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: cc4c5fea-1679-5750-bb2e-028cfd644812 (FEATURE-RawHtml.md)
  intent: Illegal attribute values make tags text (spec example 622).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d15f7364-a3db-5141-9b0e-c9f3124c63ec (FEATURE-RawHtml.md)
  intent: Illegal whitespace in tags makes them text (spec example 623).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 35be017d-a2b0-5cd6-84e3-bbe3146445b9 (FEATURE-RawHtml.md)
  intent: Missing whitespace between attributes makes the tag text (spec example 624).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 49db2860-b52a-5204-83b1-7a9701cadd4c (FEATURE-RawHtml.md)
  intent: Closing tags are recognized, including trailing whitespace before the bracket (spec example 625).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b1a064ec-1bf0-515f-b995-8f344530080f (FEATURE-RawHtml.md)
  intent: A closing tag with attributes is not valid HTML and stays text (spec example 626).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2e09ca64-8188-5473-941c-21cba6f0187d (FEATURE-RawHtml.md)
  intent: A comment containing hyphens and a line ending is passed through (spec example 627).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 6ba8bfaf-6081-5628-b4b0-6404b46c0353 (FEATURE-RawHtml.md)
  intent: The short comment forms are recognized and the trailing text is escaped (spec example 628).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 831e47d3-bd66-5ac6-ab1f-bdc0c6a6c718 (FEATURE-RawHtml.md)
  intent: A processing instruction is passed through (spec example 629).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2ab0cdcb-21a8-5aab-901d-879eec201b44 (FEATURE-RawHtml.md)
  intent: A declaration is passed through (spec example 630).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 14cec837-1ca9-54e0-a830-dedf48c71ed7 (FEATURE-RawHtml.md)
  intent: A CDATA section is passed through (spec example 631).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 58d237cf-6537-591b-b2c4-25bd31e457f4 (FEATURE-RawHtml.md)
  intent: Entity references inside an HTML attribute are preserved verbatim (spec example 632).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1e5719aa-2160-5530-930d-f48473498c21 (FEATURE-RawHtml.md)
  intent: Backslash escapes do not apply inside HTML attributes (spec example 633).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5e7fb64e-9e1e-5537-bab9-093c367fc1f4 (FEATURE-RawHtml.md)
  intent: A backslash cannot escape the closing quote of an attribute value, so the tag is text (spec example 634).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application files.The inline scanner already has backtick and `<` in its trigger set, and there is no handler for them yet. Next I'll look at the existing inline tests, the previous block's commit for conventions, and the runner's flags.The existing inline tests are clear. Before changing anything, I'll get a baseline of the unit tests and the three target spec sections.The `-I` flag dropped the script directory from the import path, so the runner couldn't find `cmark`. I'll rerun without it, as `full_test.sh` does.Baseline: the three target sections have 20, 11, and 13 failures respectively, and the full suite is at 291 failures. Before I write the parsers, I want the normative spec text for the autolink and raw HTML grammars, since the feature spec paraphrases them.The autolink email regex and the raw HTML grammar are clear. One concern: `textutil.encode_url` keeps `[` and `]` unencoded, but the feature text says brackets must become `%XX`. I'll check the existing textutil tests and the expected output for example 605 before deciding where that encoding belongs.Example 605 expects `[` and `]` to be percent-encoded, and no existing test relies on them being kept, so I'll fix that in the shared helper rather than working around it. Last, I'll check the package-contract test for module-layout constraints before adding new modules.I have what I need. The plan:

- **`codespans.py`, `autolinks.py`, `rawhtml.py`**: pure matchers (take text and position, return a value and end index), so they're testable on their own and don't import `inlines`.
- **`inlines.py`**: thin handlers for `` ` `` and `<`, plus render branches for `code`, `link`, and `html` nodes.
- **`textutil.py`**: stop treating `[` and `]` as URL-safe, as example 605 requires.

I'll start with the code span matcher.Next, the raw HTML matcher, written as a single anchored grammar that follows the spec's tag, comment, PI, declaration, and CDATA definitions.Now I'll wire the handlers into the inline scanner and add the render branches.I added an unneeded `encode_url` import there; the autolink module already does that encoding. I'll remove it and add the handlers.Now the render branches for the three new node kinds. Link destinations are HTML-escaped at render time, after percent-encoding.Next, the shared URL helper: remove `[` and `]` from the safe set, and update its comment to match.Before writing the test files, I'll run the three spec sections to see where the implementation stands.All three sections now pass completely: 22 code span, 19 autolink, and 21 raw HTML examples. Next I'll check the full conformance run for regressions against the 364-pass baseline and run the unit tests.The full suite went from 364 to 434 passing, which is more than the 44 gained in the three target sections. Other sections that use backticks or `<` may have changed too, so I need to check for regressions, not just the net count. I'll extract the old tree from `HEAD` into a scratch directory inside the build directory (not `/tmp`), run both versions, and diff the failing example numbers.No regressions: every example that passed before still passes, and 70 more now pass. The scratch directory is removed. The remaining 221 failures belong to other blocks.

Now the project's own tests. I'll add one file per story, with each test acting through `parse_inlines` or `markdown_to_html` and comparing the read-back node or HTML. Starting with code spans:I wrote a few assertions in that file carelessly: two use `or` fallbacks that make them pass trivially, and one parametrize case has a meaningless expression. I'll rewrite the file with plain, exact expectations.Now the autolink tests. These cover both the matcher's boundaries (scheme length, control characters, emails) and the link node read back from the parser.Next, the raw HTML tests. They cover each construct in the grammar, the boundary cases where a tag becomes text (illegal attribute names, values, whitespace, and missing separators), and the rule that tag contents bypass backslash escapes and entities.One of those expectations is wrong. `<a b="c\">` is a valid tag, because the backslash doesn't escape the quote and the value is `"c\"`. The case that should fail is a backslash-quote followed by more text with no whitespace before the next attribute name, so I'll correct that test.Now the textutil regression test for the bracket change, appended to the existing textutil test file.All three failures come from my test, not the code. A line that starts with `<!--`, `<?`, or `<![CDATA[` is an HTML block start under the block grammar, so it correctly bypasses the inline scanner. To test the inline fallback, the construct has to sit mid-paragraph, so I'll put a prefix before it.Next, the full unit suite, the three target sections, and a `git status` check to confirm no stray files were left in the tree.Code spans, autolinks, and raw inline HTML are implemented. All three target sections pass in full, the unit suite is green, and the full conformance run has no regressions.

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/codespans.py (new)
- commonmark_core/autolinks.py (new)
- commonmark_core/rawhtml.py (new)
- commonmark_core/inlines.py
- commonmark_core/textutil.py
- tests/test_code_spans.py (new)
- tests/test_autolinks.py (new)
- tests/test_raw_html.py (new)
- tests/test_textutil.py

SUMMARY:
- **Code spans (inl-004):** `codespans.py` holds the pure matcher. A backtick run closes only at an equal-length run; line endings become spaces; one space is stripped from each side only when both sides are spaces and the content isn't all spaces. An unmatched opener is emitted as literal text. `inlines.py` registers the `` ` `` handler and renders a `code` node.
- **Autolinks (inl-009):** `autolinks.py` matches URI autolinks (2–32 character scheme, no control characters, spaces, `<`, or `>`) and email autolinks using the spec's HTML5 regex. The label is the raw URI or address. The href is percent-encoded, with `mailto:` prepended for email. `inlines.py` builds a `link` node with a text child and no title.
- **Raw inline HTML (inl-010):** `rawhtml.py` is one anchored grammar covering open and closing tags, comments, processing instructions, declarations and CDATA. Matched text is emitted verbatim as an `html` node. A non-matching `<` falls through to escaped text.
- **Precedence:** `<` and `` ` `` are handled left to right, so whichever construct starts first consumes its span.
- **Decision:** I changed `textutil.encode_url` to percent-encode `[`, `]` and backtick. The old safe set kept brackets, but example 605 requires `%5B`/`%5D`. No existing test depended on the old behavior, and the new tests lock in the change.

Checks run (in the build directory):
- `.venv/bin/pytest -q`: 913 passed (777 before, 136 added). The new tests act through `parse_inlines` and `markdown_to_html` and compare read-back nodes or HTML.
- Spec runner, `--pattern "Code spans"`: 22 passed, 0 failed (was 2 passed, 20 failed).
- Spec runner, `--pattern "Autolinks"`: 19 passed, 0 failed (was 8 passed, 11 failed).
- Spec runner, `--pattern "Raw HTML"`: 21 passed, 0 failed (was 8 passed, 13 failed).
- Full spec runner, unfiltered: 434 passed, 221 failed (was 364 passed, 291 failed). I diffed the failing-example lists against the `HEAD` version of the code and found no newly failing examples. The remaining 221 failures belong to other blocks.
- The declared acceptance examples (cs-ex330–344 and 349–351, al-ex596–614, rh-ex615–634) all lie within those passing sections. I didn't run each AC script separately.
- Not run: `sh sources/full_test.sh` (the whole suite is still failing, so it would fail for reasons outside this block). Nothing was committed.

AC_BROKEN: none

<blueprint-decisions>
[{"spec":"FEATURE-Autolinks.md","severity":"Low","subject":"Bracket percent-encoding in shared encode_url","decision":"The spec's example 605 expects [ and ] in autolink hrefs to become %5B and %5D, but textutil.encode_url kept them as safe characters. I removed brackets from its safe set rather than encoding them in the autolink module, so later link stories get the same encoding. No existing test asserted the old behavior. Is that acceptable, or should bracket encoding stay local to autolinks?"}]
</blueprint-decisions>
