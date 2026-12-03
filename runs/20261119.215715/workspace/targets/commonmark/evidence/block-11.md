# Evidence: Block 11 · Service (block-11)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 18096
- execution id: 20261119.231347.603Z-352386b3

## Stories built
- Emphasis and strong emphasis using the delimiter-run algorithm. (inl-005) [story]
- Hard line breaks. (inl-011) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Emphasis.md (SP 9633)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)
- implements: FEATURE-HardBreaks.md (SP 3562)

## Build directory changes
- commonmark_core/emphasis.py
- commonmark_core/inlines.py
- tests/test_emphasis.py
- tests/test_hard_breaks.py
- tests/test_inlines.py

## Pre-build acceptance observation
- RED: 19d4d044-a8dc-5de7-845d-eae33c244cf4 (FEATURE-Emphasis.md)
  intent: Basic asterisk emphasis (spec example 352).
  return code: 1
  stdout:
    Example 352 (lines 6330-6334) Emphasis and strong emphasis
    *foo bar*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo bar</em></p>
    +<p>*foo bar*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '352'], returncode=1, stdout='Example 3… (+217 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "19d4d044-a8dc-5de7-845d-eae33c244cf4.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 39ac679d-b934-578a-8c4c-48f1b94d5122 (FEATURE-Emphasis.md)
  intent: An opening asterisk followed by whitespace does not open emphasis (spec example 353).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 70daab71-2b0d-5cc1-87b4-c02b2e7fee67 (FEATURE-Emphasis.md)
  intent: An asterisk preceded by an alphanumeric and followed by punctuation is not left-flanking (spec example 354).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 16bd9db1-adb8-5298-8134-edd31d0e9784 (FEATURE-Emphasis.md)
  intent: A Unicode non-breaking space counts as whitespace for flanking (spec example 355).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): f2f84803-667c-54c8-9112-29fc4e79242b (FEATURE-Emphasis.md)
  intent: Unicode symbols count as punctuation for flanking (spec example 356).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 88a6793f-b839-54fb-9c63-f6e36f14521c (FEATURE-Emphasis.md)
  intent: Intraword emphasis with asterisks is permitted (spec example 357).
  return code: 1
  stdout:
    Example 357 (lines 6387-6391) Emphasis and strong emphasis
    foo*bar*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<em>bar</em></p>
    +<p>foo*bar*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '357'], returncode=1, stdout='Example 3… (+214 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "88a6793f-b839-54fb-9c63-f6e36f14521c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 874496e5-d35e-513d-9cb4-d1149150824f (FEATURE-Emphasis.md)
  intent: Intraword asterisk emphasis between digits (spec example 358).
  return code: 1
  stdout:
    Example 358 (lines 6394-6398) Emphasis and strong emphasis
    5*6*78
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>5<em>6</em>78</p>
    +<p>5*6*78</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '358'], returncode=1, stdout='Example 3… (+208 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "874496e5-d35e-513d-9cb4-d1149150824f.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ed6e9225-8c05-5f69-8cf2-6834fb936d6a (FEATURE-Emphasis.md)
  intent: Basic underscore emphasis (spec example 359).
  return code: 1
  stdout:
    Example 359 (lines 6403-6407) Emphasis and strong emphasis
    _foo bar_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo bar</em></p>
    +<p>_foo bar_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '359'], returncode=1, stdout='Example 3… (+217 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ed6e9225-8c05-5f69-8cf2-6834fb936d6a.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): eea0e9ea-7943-51d3-ad1c-c1a4f465cbfc (FEATURE-Emphasis.md)
  intent: Underscore emphasis is not allowed inside words (spec example 362).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): c19bd58b-f728-5fc5-a9f6-f4ed10ceefad (FEATURE-Emphasis.md)
  intent: Underscore intraword rule applies to non-ASCII letters (spec example 364).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 0bde6551-6522-5abb-a55e-b3537e840192 (FEATURE-Emphasis.md)
  intent: An underscore that is both flanking but preceded by punctuation can open emphasis (spec example 366).
  return code: 1
  stdout:
    Example 366 (lines 6467-6471) Emphasis and strong emphasis
    foo-_(bar)_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo-<em>(bar)</em></p>
    +<p>foo-_(bar)_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '366'], returncode=1, stdout='Example 3… (+223 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0bde6551-6522-5abb-a55e-b3537e840192.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f59487ba-5224-5ac8-88cf-80ba56d7d0a5 (FEATURE-Emphasis.md)
  intent: Nested emphasis with punctuation around the inner span (spec example 371).
  return code: 1
  stdout:
    Example 371 (lines 6521-6525) Emphasis and strong emphasis
    *(*foo*)*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>(<em>foo</em>)</em></p>
    +<p>*(*foo*)*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '371'], returncode=1, stdout='Example 3… (+224 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f59487ba-5224-5ac8-88cf-80ba56d7d0a5.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8786857f-d4e9-51ce-af3a-157ad19a3446 (FEATURE-Emphasis.md)
  intent: Underscore emphasis nested within underscore emphasis (spec example 375).
  return code: 1
  stdout:
    Example 375 (lines 6562-6566) Emphasis and strong emphasis
    _(_foo_)_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>(<em>foo</em>)</em></p>
    +<p>_(_foo_)_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '375'], returncode=1, stdout='Example 3… (+224 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8786857f-d4e9-51ce-af3a-157ad19a3446.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 803e4d25-88cc-5507-ad91-0b2f65874624 (FEATURE-Emphasis.md)
  intent: Underscores inside an underscore-delimited span stay literal (spec example 378).
  return code: 1
  stdout:
    Example 378 (lines 6585-6589) Emphasis and strong emphasis
    _foo_bar_baz_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo_bar_baz</em></p>
    +<p>_foo_bar_baz_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '378'], returncode=1, stdout='Example 3… (+229 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "803e4d25-88cc-5507-ad91-0b2f65874624.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0c7a1a90-edd4-5146-8477-270fdd56740d (FEATURE-Emphasis.md)
  intent: Basic strong emphasis with double asterisks (spec example 380).
  return code: 1
  stdout:
    Example 380 (lines 6605-6609) Emphasis and strong emphasis
    **foo bar**
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><strong>foo bar</strong></p>
    +<p>**foo bar**</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '380'], returncode=1, stdout='Example 3… (+229 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0c7a1a90-edd4-5146-8477-270fdd56740d.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 258b6b9e-c1da-585b-b389-f549ec3da3a1 (FEATURE-Emphasis.md)
  intent: Nested strong emphasis with double underscores around punctuation (spec example 391).
  return code: 1
  stdout:
    Example 391 (lines 6704-6708) Emphasis and strong emphasis
    __foo, __bar__, baz__
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><strong>foo, <strong>bar</strong>, baz</strong></p>
    +<p>__foo, __bar__, baz__</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '391'], returncode=1, stdout='Example 3… (+272 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "258b6b9e-c1da-585b-b389-f549ec3da3a1.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7ba13a21-9def-5147-8e89-669330c823f1 (FEATURE-Emphasis.md)
  intent: Strong emphasis with intraword double underscores inside the span (spec example 404).
  return code: 1
  stdout:
    Example 404 (lines 6831-6835) Emphasis and strong emphasis
    __foo__bar__baz__
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><strong>foo__bar__baz</strong></p>
    +<p>__foo__bar__baz__</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '404'], returncode=1, stdout='Example 4… (+247 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7ba13a21-9def-5147-8e89-669330c823f1.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ac3d5056-ba78-5662-b3ff-d65e4bb6101f (FEATURE-Emphasis.md)
  intent: Emphasis may span a line ending (spec example 407).
  return code: 1
  stdout:
    Example 407 (lines 6861-6867) Emphasis and strong emphasis
    *foo
    bar*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo bar</em></p>
    +<p>*foo bar*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '407'], returncode=1, stdout='Example 4… (+218 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ac3d5056-ba78-5662-b3ff-d65e4bb6101f.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 230e9ad2-e823-5bb1-976b-26ef93e284de (FEATURE-Emphasis.md)
  intent: Emphasis nested directly within emphasis using the same delimiter (spec example 411).
  return code: 1
  stdout:
    Example 411 (lines 6894-6898) Emphasis and strong emphasis
    *foo *bar**
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo <em>bar</em></em></p>
    +<p>*foo *bar**</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '411'], returncode=1, stdout='Example 4… (+230 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "230e9ad2-e823-5bb1-976b-26ef93e284de.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 83a1ed11-f596-521c-8bb9-3ac85ba8f7c6 (FEATURE-Emphasis.md)
  intent: Strong emphasis inside emphasis with no interior whitespace (spec example 413).
  return code: 1
  stdout:
    Example 413 (lines 6907-6911) Emphasis and strong emphasis
    *foo**bar**baz*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo<strong>bar</strong>baz</em></p>
    +<p>*foo**bar**baz*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '413'], returncode=1, stdout='Example 4… (+248 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "83a1ed11-f596-521c-8bb9-3ac85ba8f7c6.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3363fee0-6067-51f3-9790-259b1ee323bc (FEATURE-Emphasis.md)
  intent: The multiple-of-3 rule prevents two consecutive emphasis sections (spec example 414).
  return code: 1
  stdout:
    Example 414 (lines 6931-6935) Emphasis and strong emphasis
    *foo**bar*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo**bar</em></p>
    +<p>*foo**bar*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '414'], returncode=1, stdout='Example 4… (+220 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3363fee0-6067-51f3-9790-259b1ee323bc.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 62bcceea-38b8-57dd-9256-820cf806abab (FEATURE-Emphasis.md)
  intent: Long delimiter runs with leftover literal asterisks outside the nesting (spec example 419).
  return code: 1
  stdout:
    Example 419 (lines 6975-6979) Emphasis and strong emphasis
    foo******bar*********baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<strong><strong><strong>bar</strong></strong></strong>***baz</p>
    +<p>foo******bar*********baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '419'], returncode=1, stdout='Example 4… (+294 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "62bcceea-38b8-57dd-9256-820cf806abab.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: dc811732-2a58-5643-a6e8-e9a3d76dd8b5 (FEATURE-Emphasis.md)
  intent: Indefinite levels of mixed emphasis and strong emphasis nesting (spec example 420).
  return code: 1
  stdout:
    Example 420 (lines 6984-6988) Emphasis and strong emphasis
    *foo **bar *baz* bim** bop*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo <strong>bar <em>baz</em> bim</strong> bop</em></p>
    +<p>*foo **bar *baz* bim** bop*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '420'], returncode=1, stdout='Example 4… (+291 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "dc811732-2a58-5643-a6e8-e9a3d76dd8b5.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ce60b585-61fa-5bbb-91c7-9001c9414413 (FEATURE-Emphasis.md)
  intent: Strong and emphasis nesting across a line ending (spec example 434).
  return code: 1
  stdout:
    Example 434 (lines 7097-7103) Emphasis and strong emphasis
    **foo *bar **baz**
    bim* bop**
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><strong>foo <em>bar <strong>baz</strong> bim</em> bop</strong></p>
    +<p>**foo *bar **baz** bim* bop**</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '434'], returncode=1, stdout='Example 4… (+304 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ce60b585-61fa-5bbb-91c7-9001c9414413.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4e6f8f21-aa70-56cb-bdf7-961324f24fa8 (FEATURE-Emphasis.md)
  intent: An escaped asterisk inside emphasis is allowed at the span edge (spec example 439).
  return code: 1
  stdout:
    Example 439 (lines 7139-7143) Emphasis and strong emphasis
    foo *\**
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo <em>*</em></p>
    +<p>foo ***</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '439'], returncode=1, stdout='Example 4… (+213 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4e6f8f21-aa70-56cb-bdf7-961324f24fa8.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5c54aa1d-7d3c-5383-9973-becaf6402df6 (FEATURE-Emphasis.md)
  intent: Unmatched excess opening asterisks appear outside the emphasis (spec example 444).
  return code: 1
  stdout:
    Example 444 (lines 7178-7182) Emphasis and strong emphasis
    **foo*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>*<em>foo</em></p>
    +<p>**foo*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '444'], returncode=1, stdout='Example 4… (+208 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5c54aa1d-7d3c-5383-9973-becaf6402df6.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9f3554c7-cac5-5cc7-964a-f29139c67999 (FEATURE-Emphasis.md)
  intent: Four opening asterisks and one closer leave three literal asterisks outside (spec example 447).
  return code: 1
  stdout:
    Example 447 (lines 7199-7203) Emphasis and strong emphasis
    ****foo*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>***<em>foo</em></p>
    +<p>****foo*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '447'], returncode=1, stdout='Example 4… (+214 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9f3554c7-cac5-5cc7-964a-f29139c67999.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1c2c14e6-091a-5226-b894-0d7d4650e855 (FEATURE-Emphasis.md)
  intent: Unmatched excess underscores appear outside the emphasis (spec example 456).
  return code: 1
  stdout:
    Example 456 (lines 7265-7269) Emphasis and strong emphasis
    __foo_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>_<em>foo</em></p>
    +<p>__foo_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '456'], returncode=1, stdout='Example 4… (+208 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1c2c14e6-091a-5226-b894-0d7d4650e855.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 17648e16-6539-516e-9018-288c196b1ef9 (FEATURE-Emphasis.md)
  intent: Three opening underscores and a double closer leave one literal underscore (spec example 458).
  return code: 1
  stdout:
    Example 458 (lines 7283-7287) Emphasis and strong emphasis
    ___foo__
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>_<strong>foo</strong></p>
    +<p>___foo__</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '458'], returncode=1, stdout='Example 4… (+220 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "17648e16-6539-516e-9018-288c196b1ef9.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5568c92c-38a0-5ca6-abae-96c75d932fdb (FEATURE-Emphasis.md)
  intent: Emphasis directly inside emphasis requires different delimiters (spec example 463).
  return code: 1
  stdout:
    Example 463 (lines 7321-7325) Emphasis and strong emphasis
    *_foo_*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em><em>foo</em></em></p>
    +<p>*_foo_*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '463'], returncode=1, stdout='Example 4… (+218 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5568c92c-38a0-5ca6-abae-96c75d932fdb.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 68b65f73-d0d9-5ddf-9659-e5f490d4849b (FEATURE-Emphasis.md)
  intent: Triple asterisks produce emphasis wrapping strong emphasis (spec example 469).
  return code: 1
  stdout:
    Example 469 (lines 7372-7376) Emphasis and strong emphasis
    ***foo***
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em><strong>foo</strong></em></p>
    +<p>***foo***</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '469'], returncode=1, stdout='Example 4… (+230 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "68b65f73-d0d9-5ddf-9659-e5f490d4849b.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 720520f5-4ce1-5011-ba87-3225fc520ad3 (FEATURE-Emphasis.md)
  intent: When two spans overlap, the first takes precedence (spec example 471).
  return code: 1
  stdout:
    Example 471 (lines 7388-7392) Emphasis and strong emphasis
    *foo _bar* baz_
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo _bar</em> baz_</p>
    +<p>*foo _bar* baz_</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '471'], returncode=1, stdout='Example 4… (+235 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "720520f5-4ce1-5011-ba87-3225fc520ad3.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9063f8e1-4eca-51ba-b183-1a18545f7f01 (FEATURE-Emphasis.md)
  intent: Overlapping strong and emphasis spans resolve to the first one (spec example 472).
  return code: 1
  stdout:
    Example 472 (lines 7395-7399) Emphasis and strong emphasis
    *foo __bar *baz bim__ bam*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>foo <strong>bar *baz bim</strong> bam</em></p>
    +<p>*foo __bar *baz bim__ bam*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '472'], returncode=1, stdout='Example 4… (+281 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9063f8e1-4eca-51ba-b183-1a18545f7f01.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: bd6bc290-9d81-5027-a6ab-08417193fbba (FEATURE-Emphasis.md)
  intent: With two spans sharing a closer, the shorter one that opens later wins (spec example 473).
  return code: 1
  stdout:
    Example 473 (lines 7404-7408) Emphasis and strong emphasis
    **foo **bar baz**
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>**foo <strong>bar baz</strong></p>
    +<p>**foo **bar baz**</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '473'], returncode=1, stdout='Example 4… (+247 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "bd6bc290-9d81-5027-a6ab-08417193fbba.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 1e96e95d-44d0-5e17-a73f-1a0c448a935e (FEATURE-Emphasis.md)
  intent: Raw HTML binds more tightly than emphasis, so an asterisk in an attribute value is not a delimiter (spec example 477).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 2cedf84c-0adb-5180-960f-6c1f9639d2fa (FEATURE-Emphasis.md)
  intent: A code span binds more tightly than emphasis, so an asterisk inside it is not a delimiter (spec example 480).
  return code: 1
  stdout:
    Example 480 (lines 7455-7459) Emphasis and strong emphasis
    *a `*`*
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><em>a <code>*</code></em></p>
    +<p>*a <code>*</code>*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', 'Emphasis and strong emphasis', '--number', '480'], returncode=1, stdout='Example 4… (+233 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2cedf84c-0adb-5180-960f-6c1f9639d2fa.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 5c5176dc-dc51-5860-9c36-cd54df75d631 (FEATURE-Emphasis.md)
  intent: An autolink binds more tightly than emphasis, so asterisks inside its URI are not delimiters (spec example 482).
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: cfc041e2-bc33-5821-b7a1-136c66bdf48a (FEATURE-HardBreaks.md)
  intent: Two trailing spaces before a line ending produce a hard break.
  return code: 1
  stdout:
    Example 636 (lines 9251-9257) Hard line breaks
    foo  
    baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<br>baz</p>
    +<p>foo baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+363 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cfc041e2-bc33-5821-b7a1-136c66bdf48a.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 12ea6c33-b4de-5aba-869a-be3f8fc68cd1 (FEATURE-HardBreaks.md)
  intent: A trailing backslash before a line ending produces a hard break.
  return code: 1
  stdout:
    Example 637 (lines 9263-9269) Hard line breaks
    foo\
    baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<br>baz</p>
    +<p>foo\ baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+365 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "12ea6c33-b4de-5aba-869a-be3f8fc68cd1.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 266a5985-14f7-585d-a5fa-a8dfd2c4c376 (FEATURE-HardBreaks.md)
  intent: More than two trailing spaces still produce a single hard break.
  return code: 1
  stdout:
    Example 638 (lines 9274-9280) Hard line breaks
    foo       
    baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<br>baz</p>
    +<p>foo baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+368 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "266a5985-14f7-585d-a5fa-a8dfd2c4c376.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2bc2c54d-41a8-5b7c-ab2c-50b539864910 (FEATURE-HardBreaks.md)
  intent: Leading spaces on the line after a space-style hard break are dropped.
  return code: 1
  stdout:
    Example 639 (lines 9285-9291) Hard line breaks
    foo  
         bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<br>bar</p>
    +<p>foo bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+368 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2bc2c54d-41a8-5b7c-ab2c-50b539864910.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1fd59eea-c6ff-50a1-967c-96207ec76756 (FEATURE-HardBreaks.md)
  intent: Leading spaces on the line after a backslash-style hard break are dropped.
  return code: 1
  stdout:
    Example 640 (lines 9294-9300) Hard line breaks
    foo\
         bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>foo<br>bar</p>
    +<p>foo\ bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+370 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1fd59eea-c6ff-50a1-967c-96207ec76756.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 45bc5850-9e87-507a-87e3-22afae5eba85 (FEATURE-HardBreaks.md)
  intent: A line ending with trailing spaces inside a code span is treated as a space, not a hard break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 7a9840f2-55aa-5573-884d-6a2700414a3e (FEATURE-HardBreaks.md)
  intent: A trailing backslash inside a code span stays literal and does not break the line.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 3f6c4e68-6d54-52c7-8ded-7044ab568064 (FEATURE-HardBreaks.md)
  intent: Trailing spaces inside a raw HTML tag spanning two lines do not create a hard break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 47daa2f3-c403-5d45-a326-2d321143ca73 (FEATURE-HardBreaks.md)
  intent: A backslash inside a raw HTML tag spanning two lines is kept verbatim and does not create a hard break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 57c41ef1-5b81-5d9a-8c9e-bcc0f3367176 (FEATURE-HardBreaks.md)
  intent: A backslash at the very end of a paragraph stays a literal backslash.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 666991d0-f192-5962-990d-a1d4f62538f0 (FEATURE-HardBreaks.md)
  intent: Trailing spaces at the very end of a paragraph are stripped without producing a break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 549296e7-a0dd-571a-8324-f56422b7c246 (FEATURE-HardBreaks.md)
  intent: A backslash at the end of an ATX heading stays literal.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 8bbe1889-87b3-5914-88de-31130b2a693f (FEATURE-HardBreaks.md)
  intent: Trailing spaces at the end of an ATX heading are stripped without producing a break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: 19d4d044-a8dc-5de7-845d-eae33c244cf4 (FEATURE-Emphasis.md)
  intent: Basic asterisk emphasis (spec example 352).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 39ac679d-b934-578a-8c4c-48f1b94d5122 (FEATURE-Emphasis.md)
  intent: An opening asterisk followed by whitespace does not open emphasis (spec example 353).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 70daab71-2b0d-5cc1-87b4-c02b2e7fee67 (FEATURE-Emphasis.md)
  intent: An asterisk preceded by an alphanumeric and followed by punctuation is not left-flanking (spec example 354).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 16bd9db1-adb8-5298-8134-edd31d0e9784 (FEATURE-Emphasis.md)
  intent: A Unicode non-breaking space counts as whitespace for flanking (spec example 355).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f2f84803-667c-54c8-9112-29fc4e79242b (FEATURE-Emphasis.md)
  intent: Unicode symbols count as punctuation for flanking (spec example 356).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 88a6793f-b839-54fb-9c63-f6e36f14521c (FEATURE-Emphasis.md)
  intent: Intraword emphasis with asterisks is permitted (spec example 357).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 874496e5-d35e-513d-9cb4-d1149150824f (FEATURE-Emphasis.md)
  intent: Intraword asterisk emphasis between digits (spec example 358).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ed6e9225-8c05-5f69-8cf2-6834fb936d6a (FEATURE-Emphasis.md)
  intent: Basic underscore emphasis (spec example 359).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: eea0e9ea-7943-51d3-ad1c-c1a4f465cbfc (FEATURE-Emphasis.md)
  intent: Underscore emphasis is not allowed inside words (spec example 362).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: c19bd58b-f728-5fc5-a9f6-f4ed10ceefad (FEATURE-Emphasis.md)
  intent: Underscore intraword rule applies to non-ASCII letters (spec example 364).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0bde6551-6522-5abb-a55e-b3537e840192 (FEATURE-Emphasis.md)
  intent: An underscore that is both flanking but preceded by punctuation can open emphasis (spec example 366).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f59487ba-5224-5ac8-88cf-80ba56d7d0a5 (FEATURE-Emphasis.md)
  intent: Nested emphasis with punctuation around the inner span (spec example 371).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8786857f-d4e9-51ce-af3a-157ad19a3446 (FEATURE-Emphasis.md)
  intent: Underscore emphasis nested within underscore emphasis (spec example 375).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 803e4d25-88cc-5507-ad91-0b2f65874624 (FEATURE-Emphasis.md)
  intent: Underscores inside an underscore-delimited span stay literal (spec example 378).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0c7a1a90-edd4-5146-8477-270fdd56740d (FEATURE-Emphasis.md)
  intent: Basic strong emphasis with double asterisks (spec example 380).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 258b6b9e-c1da-585b-b389-f549ec3da3a1 (FEATURE-Emphasis.md)
  intent: Nested strong emphasis with double underscores around punctuation (spec example 391).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7ba13a21-9def-5147-8e89-669330c823f1 (FEATURE-Emphasis.md)
  intent: Strong emphasis with intraword double underscores inside the span (spec example 404).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ac3d5056-ba78-5662-b3ff-d65e4bb6101f (FEATURE-Emphasis.md)
  intent: Emphasis may span a line ending (spec example 407).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 230e9ad2-e823-5bb1-976b-26ef93e284de (FEATURE-Emphasis.md)
  intent: Emphasis nested directly within emphasis using the same delimiter (spec example 411).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 83a1ed11-f596-521c-8bb9-3ac85ba8f7c6 (FEATURE-Emphasis.md)
  intent: Strong emphasis inside emphasis with no interior whitespace (spec example 413).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3363fee0-6067-51f3-9790-259b1ee323bc (FEATURE-Emphasis.md)
  intent: The multiple-of-3 rule prevents two consecutive emphasis sections (spec example 414).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 62bcceea-38b8-57dd-9256-820cf806abab (FEATURE-Emphasis.md)
  intent: Long delimiter runs with leftover literal asterisks outside the nesting (spec example 419).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: dc811732-2a58-5643-a6e8-e9a3d76dd8b5 (FEATURE-Emphasis.md)
  intent: Indefinite levels of mixed emphasis and strong emphasis nesting (spec example 420).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ce60b585-61fa-5bbb-91c7-9001c9414413 (FEATURE-Emphasis.md)
  intent: Strong and emphasis nesting across a line ending (spec example 434).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4e6f8f21-aa70-56cb-bdf7-961324f24fa8 (FEATURE-Emphasis.md)
  intent: An escaped asterisk inside emphasis is allowed at the span edge (spec example 439).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5c54aa1d-7d3c-5383-9973-becaf6402df6 (FEATURE-Emphasis.md)
  intent: Unmatched excess opening asterisks appear outside the emphasis (spec example 444).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9f3554c7-cac5-5cc7-964a-f29139c67999 (FEATURE-Emphasis.md)
  intent: Four opening asterisks and one closer leave three literal asterisks outside (spec example 447).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1c2c14e6-091a-5226-b894-0d7d4650e855 (FEATURE-Emphasis.md)
  intent: Unmatched excess underscores appear outside the emphasis (spec example 456).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 17648e16-6539-516e-9018-288c196b1ef9 (FEATURE-Emphasis.md)
  intent: Three opening underscores and a double closer leave one literal underscore (spec example 458).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5568c92c-38a0-5ca6-abae-96c75d932fdb (FEATURE-Emphasis.md)
  intent: Emphasis directly inside emphasis requires different delimiters (spec example 463).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 68b65f73-d0d9-5ddf-9659-e5f490d4849b (FEATURE-Emphasis.md)
  intent: Triple asterisks produce emphasis wrapping strong emphasis (spec example 469).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 720520f5-4ce1-5011-ba87-3225fc520ad3 (FEATURE-Emphasis.md)
  intent: When two spans overlap, the first takes precedence (spec example 471).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9063f8e1-4eca-51ba-b183-1a18545f7f01 (FEATURE-Emphasis.md)
  intent: Overlapping strong and emphasis spans resolve to the first one (spec example 472).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: bd6bc290-9d81-5027-a6ab-08417193fbba (FEATURE-Emphasis.md)
  intent: With two spans sharing a closer, the shorter one that opens later wins (spec example 473).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1e96e95d-44d0-5e17-a73f-1a0c448a935e (FEATURE-Emphasis.md)
  intent: Raw HTML binds more tightly than emphasis, so an asterisk in an attribute value is not a delimiter (spec example 477).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2cedf84c-0adb-5180-960f-6c1f9639d2fa (FEATURE-Emphasis.md)
  intent: A code span binds more tightly than emphasis, so an asterisk inside it is not a delimiter (spec example 480).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5c5176dc-dc51-5860-9c36-cd54df75d631 (FEATURE-Emphasis.md)
  intent: An autolink binds more tightly than emphasis, so asterisks inside its URI are not delimiters (spec example 482).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: cfc041e2-bc33-5821-b7a1-136c66bdf48a (FEATURE-HardBreaks.md)
  intent: Two trailing spaces before a line ending produce a hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 12ea6c33-b4de-5aba-869a-be3f8fc68cd1 (FEATURE-HardBreaks.md)
  intent: A trailing backslash before a line ending produces a hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 266a5985-14f7-585d-a5fa-a8dfd2c4c376 (FEATURE-HardBreaks.md)
  intent: More than two trailing spaces still produce a single hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2bc2c54d-41a8-5b7c-ab2c-50b539864910 (FEATURE-HardBreaks.md)
  intent: Leading spaces on the line after a space-style hard break are dropped.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1fd59eea-c6ff-50a1-967c-96207ec76756 (FEATURE-HardBreaks.md)
  intent: Leading spaces on the line after a backslash-style hard break are dropped.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 45bc5850-9e87-507a-87e3-22afae5eba85 (FEATURE-HardBreaks.md)
  intent: A line ending with trailing spaces inside a code span is treated as a space, not a hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7a9840f2-55aa-5573-884d-6a2700414a3e (FEATURE-HardBreaks.md)
  intent: A trailing backslash inside a code span stays literal and does not break the line.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3f6c4e68-6d54-52c7-8ded-7044ab568064 (FEATURE-HardBreaks.md)
  intent: Trailing spaces inside a raw HTML tag spanning two lines do not create a hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 47daa2f3-c403-5d45-a326-2d321143ca73 (FEATURE-HardBreaks.md)
  intent: A backslash inside a raw HTML tag spanning two lines is kept verbatim and does not create a hard break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 57c41ef1-5b81-5d9a-8c9e-bcc0f3367176 (FEATURE-HardBreaks.md)
  intent: A backslash at the very end of a paragraph stays a literal backslash.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 666991d0-f192-5962-990d-a1d4f62538f0 (FEATURE-HardBreaks.md)
  intent: Trailing spaces at the very end of a paragraph are stripped without producing a break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 549296e7-a0dd-571a-8324-f56422b7c246 (FEATURE-HardBreaks.md)
  intent: A backslash at the end of an ATX heading stays literal.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8bbe1889-87b3-5914-88de-31130b2a693f (FEATURE-HardBreaks.md)
  intent: Trailing spaces at the end of an ATX heading are stripped without producing a break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application files.The tree is clean and has a lot of existing inline code. Next I'll read the inline parser, renderer, and related modules before changing anything.The inline framework is in place: `*`, `_`, `[`, `]`, `!` are triggers with no handlers yet, and the line-ending handler produces only soft breaks. Next I'll read the spec's process-emphasis appendix and get a baseline from the existing tests and the scoped conformance checks.The spec appendix is clear. Before writing code, I'll check the existing test conventions and the baseline result of the scoped conformance patterns.Baseline: the emphasis section has 87 failing examples and the hard-break section has 7 failing, with the existing 913 unit tests passing. I'll implement the delimiter stack and `process_emphasis` directly from the appendix in a new `emphasis.py` module, then wire it into the inline scanner.Next I'll wire the delimiter stack into the inline parser: a non-merging delimiter node, the run handler, end-of-text processing, and the hard-break logic in the line-ending handler.All edits applied. Now I'll run the existing unit tests and the two scoped conformance sections.Two things to look at. The hard-break section now passes 15/15, and emphasis passes 126 of 132 scoped examples. The one unit-test failure is `test_spaces_before_line_ending_are_removed`, which asserts that three trailing spaces give a soft break. The spec (example 636 and the HardBreaks feature) says two or more spaces give a hard break, so that test encodes behavior this step changes. I'll check the neighbouring tests and the six remaining emphasis failures before deciding anything.The six remaining emphasis failures (examples 406, 421, 424, 435, 475, 476) all contain inline links, which the spec's Feature gates to the later link story. None of them is in this block's acceptance list, and the 126 non-link examples pass.

For the unit test, I'll correct it to the specified behavior (three spaces is a hard break, one space is a soft break) and report the change. Then I'll add tests for emphasis and hard breaks that read back the node tree and the rendered HTML.Next, the hard-break test file. Then I'll run both new files and check each expectation against the spec, not just against whatever the code produces.Both failures are mistakes in my test expectations, not in the code:
- `*` between whitespace and `!` is left-flanking (followed by punctuation but preceded by whitespace), so `(True, False)` is correct.
- `* foo bar*` at line start is a bullet list at block level, so the inline case needs a leading letter.

I'll fix both expectations and rerun.Two of my comments were inaccurate: the `*foo**bar**baz*` test isn't about an unmatched opener, and the `_foo*` comment cites the wrong example. I'll correct those, then run the full suite and both scoped conformance sections.All 988 unit tests pass, and every declared acceptance example exits 0. A zero exit could be vacuous if the filter matched nothing, so I'll confirm a sample actually executed and look at the working-tree changes.RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/emphasis.py (new)
- commonmark_core/inlines.py
- tests/test_inlines.py
- tests/test_emphasis.py (new)
- tests/test_hard_breaks.py (new)

SUMMARY:
- **Emphasis (inl-005):** `emphasis.py` holds the flanking rules (Unicode whitespace and punctuation, with the `_` intraword rules), a doubly linked `DelimiterStack`, and `process_emphasis(stack, nodes, stack_bottom, wrap)`. It follows the appendix procedure, including `openers_bottom` keyed by delimiter, closer length mod 3, and can-open, plus the multiple-of-3 rule. The inline parser owns the stack, `*` and `_` runs get their own delimiter nodes, and processing runs once at the end of the inline text. Leftover delimiters render as literal text. `emph` and `strong` nodes render as `<em>` and `<strong>`. `stack_bottom` is supported so the link story can pass a bracket entry.
- **Hard breaks (inl-011):** the line-ending handler now emits a `hard_break` node for two or more trailing spaces, or for an unescaped trailing backslash, which is removed from the output. Otherwise it stays a soft break. Code spans and raw HTML consume their own line endings before this handler runs, and paragraph and heading trailing whitespace is already stripped, so no break occurs there.
- **Existing test corrected:** `test_spaces_before_line_ending_are_removed` asserted that three spaces give a soft break. That contradicts spec example 638 and the HardBreaks feature, so I changed it to a hard break and added a one-space soft-break test. Please confirm this is the behavior you want.

Choices I made that you can redirect:
- The valid-opener rule follows the appendix wording, not the Feature's paraphrase. The two are equivalent.
- A backslash break keeps any spaces before the backslash, as cmark does.
- Adjacent text nodes are merged after processing, so the node tree stays clean.

Checks run in this step (all in the build directory):
- `.venv/bin/pytest -q`: 988 passed, 0 failed. Baseline was 913 passed.
- All 35 Emphasis acceptance examples (352–482) and all 13 Hard line breaks acceptance examples (636–650) were run individually with the declared commands. Each exited 0 with "1 passed".
- Full scoped section runs: Emphasis 126 passed, 6 failed; Hard line breaks 15 passed, 0 failed.

The 6 emphasis failures are examples 406, 421, 424, 435, 475 and 476. All contain inline links, which the Feature gates to the later link story. None is in this block's acceptance list. I did not run the unscoped `sources/full_test.sh`.

BLOCKERS:
- None for this block.

<blueprint-decisions>
[{"spec":"FEATURE-HardBreaks.md","severity":"Low","subject":"Existing unit test for three trailing spaces","decision":"tests/test_inlines.py asserted a soft break for three trailing spaces, which contradicts the spec and this feature (two or more spaces make a hard break). I changed that test to expect a hard break and added a one-space soft-break test. Is that acceptable?"}]
</blueprint-decisions>
