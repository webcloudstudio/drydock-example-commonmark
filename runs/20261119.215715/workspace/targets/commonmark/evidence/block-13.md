# Evidence: Block 13 · Service (block-13)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 8354
- execution id: 20261119.232236.235Z-0998cd93

## Stories built
- Reference links: full, collapsed, shortcut. (inl-007) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-ReferenceLinks.md (SP 3708)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/inlines.py
- tests/test_reference_links.py

## Pre-build acceptance observation
- RED: 5a6559a0-fbca-55b1-a730-0c6f5917ddd5 (FEATURE-ReferenceLinks.md)
  intent: A full reference link resolves its label against a definition and takes the definition's destination and title.
  return code: 1
  stdout:
    Example 529 (lines 8014-8020) Links
    [foo][bar]
    
    [bar]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url" title="title">foo</a></p>
    +<p>[foo][bar]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+393 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5a6559a0-fbca-55b1-a730-0c6f5917ddd5.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3fd81a99-e599-5eea-9d99-c9f4b1051ba0 (FEATURE-ReferenceLinks.md)
  intent: Label matching is case-insensitive for full references.
  return code: 1
  stdout:
    Example 541 (lines 8143-8149) Links
    [foo][BaR]
    
    [bar]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url" title="title">foo</a></p>
    +<p>[foo][BaR]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+393 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3fd81a99-e599-5eea-9d99-c9f4b1051ba0.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 18172820-2f55-5373-bdeb-a405e4df9ab9 (FEATURE-ReferenceLinks.md)
  intent: Consecutive internal whitespace and line endings in labels collapse to a single space for matching.
  return code: 1
  stdout:
    Example 543 (lines 8166-8173) Links
    [Foo
      bar]: /url
    
    [Baz][Foo bar]
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url">Baz</a></p>
    +<p>[Baz][Foo bar]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+386 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "18172820-2f55-5373-bdeb-a405e4df9ab9.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 542ea331-dd6a-56d0-9135-7e1327339c7a (FEATURE-ReferenceLinks.md)
  intent: A space between the link text and the link label prevents a full reference, leaving the first bracket pair literal.
  return code: 1
  stdout:
    Example 544 (lines 8179-8185) Links
    [foo] [bar]
    
    [bar]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo] <a href="/url" title="title">bar</a></p>
    +<p>[foo] [bar]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+401 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "542ea331-dd6a-56d0-9135-7e1327339c7a.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 42f85107-4b43-5954-baa3-b87d767e7851 (FEATURE-ReferenceLinks.md)
  intent: A line ending between the link text and the link label also prevents a full reference.
  return code: 1
  stdout:
    Example 545 (lines 8188-8196) Links
    [foo]
    [bar]
    
    [bar]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo] <a href="/url" title="title">bar</a></p>
    +<p>[foo] [bar]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+402 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "42f85107-4b43-5954-baa3-b87d767e7851.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7e9ad9ea-fe67-5241-8f91-9e8f3730c1a5 (FEATURE-ReferenceLinks.md)
  intent: A collapsed reference link uses its own text as the label.
  return code: 1
  stdout:
    Example 555 (lines 8342-8348) Links
    [foo][]
    
    [foo]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url" title="title">foo</a></p>
    +<p>[foo][]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+387 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7e9ad9ea-fe67-5241-8f91-9e8f3730c1a5.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 1b617aee-dce9-5ea6-9342-94543e5f3ddb (FEATURE-ReferenceLinks.md)
  intent: A shortcut reference link resolves from a bare bracketed label.
  return code: 1
  stdout:
    Example 559 (lines 8395-8401) Links
    [foo]
    
    [foo]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url" title="title">foo</a></p>
    +<p>[foo]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+383 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "1b617aee-dce9-5ea6-9342-94543e5f3ddb.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5588bc0a-1311-5717-8bfd-aec0dc9ac3f8 (FEATURE-ReferenceLinks.md)
  intent: A full reference takes precedence over a shortcut reference when both labels are defined.
  return code: 1
  stdout:
    Example 567 (lines 8480-8487) Links
    [foo][bar]
    
    [foo]: /url1
    [bar]: /url2
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url2">foo</a></p>
    +<p>[foo][bar]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+387 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5588bc0a-1311-5717-8bfd-aec0dc9ac3f8.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 946723e6-212e-5b4a-9eef-d94a25f00e3a (FEATURE-ReferenceLinks.md)
  intent: An inline link takes precedence over a reference definition; text that is not a valid inline form falls back to the shortcut reference.
  return code: 1
  stdout:
    Example 570 (lines 8507-8513) Links
    [foo](not a link)
    
    [foo]: /url1
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url1">foo</a>(not a link)</p>
    +<p>[foo](not a link)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+399 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "946723e6-212e-5b4a-9eef-d94a25f00e3a.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ffbeca3e-968c-5bac-90f8-bd50c1ddb520 (FEATURE-ReferenceLinks.md)
  intent: In a chain of bracket pairs, the second pair resolves as a reference and the first stays literal text.
  return code: 1
  stdout:
    Example 571 (lines 8518-8524) Links
    [foo][bar][baz]
    
    [baz]: /url
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo]<a href="/url">bar</a></p>
    +<p>[foo][bar][baz]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+386 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ffbeca3e-968c-5bac-90f8-bd50c1ddb520.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e2e73dd9-2e02-5816-90df-44a9b7dda90b (FEATURE-ReferenceLinks.md)
  intent: When both the first and last bracket pairs are defined, the first resolves as a full reference and the last as a shortcut.
  return code: 1
  stdout:
    Example 572 (lines 8530-8537) Links
    [foo][bar][baz]
    
    [baz]: /url1
    [bar]: /url2
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><a href="/url2">foo</a><a href="/url1">baz</a></p>
    +<p>[foo][bar][baz]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+420 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e2e73dd9-2e02-5816-90df-44a9b7dda90b.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 846f5d9e-9c33-5ee0-af61-cdfc24f3db9d (FEATURE-ReferenceLinks.md)
  intent: A shortcut is not formed when a label follows, even if that following label is undefined.
  return code: 1
  stdout:
    Example 573 (lines 8543-8550) Links
    [foo][bar][baz]
    
    [baz]: /url1
    [foo]: /url2
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>[foo]<a href="/url1">bar</a></p>
    +<p>[foo][bar][baz]</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+402 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "846f5d9e-9c33-5ee0-af61-cdfc24f3db9d.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 5a6559a0-fbca-55b1-a730-0c6f5917ddd5 (FEATURE-ReferenceLinks.md)
  intent: A full reference link resolves its label against a definition and takes the definition's destination and title.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3fd81a99-e599-5eea-9d99-c9f4b1051ba0 (FEATURE-ReferenceLinks.md)
  intent: Label matching is case-insensitive for full references.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 18172820-2f55-5373-bdeb-a405e4df9ab9 (FEATURE-ReferenceLinks.md)
  intent: Consecutive internal whitespace and line endings in labels collapse to a single space for matching.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 542ea331-dd6a-56d0-9135-7e1327339c7a (FEATURE-ReferenceLinks.md)
  intent: A space between the link text and the link label prevents a full reference, leaving the first bracket pair literal.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 42f85107-4b43-5954-baa3-b87d767e7851 (FEATURE-ReferenceLinks.md)
  intent: A line ending between the link text and the link label also prevents a full reference.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7e9ad9ea-fe67-5241-8f91-9e8f3730c1a5 (FEATURE-ReferenceLinks.md)
  intent: A collapsed reference link uses its own text as the label.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 1b617aee-dce9-5ea6-9342-94543e5f3ddb (FEATURE-ReferenceLinks.md)
  intent: A shortcut reference link resolves from a bare bracketed label.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5588bc0a-1311-5717-8bfd-aec0dc9ac3f8 (FEATURE-ReferenceLinks.md)
  intent: A full reference takes precedence over a shortcut reference when both labels are defined.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 946723e6-212e-5b4a-9eef-d94a25f00e3a (FEATURE-ReferenceLinks.md)
  intent: An inline link takes precedence over a reference definition; text that is not a valid inline form falls back to the shortcut reference.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ffbeca3e-968c-5bac-90f8-bd50c1ddb520 (FEATURE-ReferenceLinks.md)
  intent: In a chain of bracket pairs, the second pair resolves as a reference and the first stays literal text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e2e73dd9-2e02-5816-90df-44a9b7dda90b (FEATURE-ReferenceLinks.md)
  intent: When both the first and last bracket pairs are defined, the first resolves as a full reference and the last as a shortcut.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 846f5d9e-9c33-5ee0-af61-cdfc24f3db9d (FEATURE-ReferenceLinks.md)
  intent: A shortcut is not formed when a label follows, even if that following label is undefined.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by checking the current state of the build directory.The combined output was too large, so I'll read the key files individually.The inline link code is in place. Next I'll check the delimiter model, how the refmap is populated, and the current state of the Links spec section.The Links section currently has 36 failures. Next I'll check how the refmap is stored and how the harness reports failures, so I can target the reference-link examples.Several failing examples (533, for instance) involve images, which the spec gates to a later story. I'll implement the reference forms, then sort out what remains. First I'll check the existing test conventions.I have what I need. The plan, all in `commonmark_core/inlines.py` plus a small helper in the same module:

- Record each `[` opener's source index so the shortcut label can be taken from the raw text.
- After the inline tail fails, try the full form (`[text][label]`), then collapsed (`[text][]`), then shortcut (`[text]`). The shortcut is only tried when no label follows.
- Reuse `parse_label` for label validity and `normalize_label` for matching. Reuse `_build_link` so links never nest.The edits are in. Next I'll rerun the Links section and the project test suite to see where things stand.Reference-link examples now pass. Three Links examples still fail: 519, 522 and 533. I'll look at 519 and 522 to see whether they belong to this block.All three remaining failures are image examples (`![...]`). Images are not implemented yet, and the spec gates example 533 to a later story, so they are outside this block. Next I'll add a dedicated test file for the reference forms, using full-document HTML comparisons as the oracle.Before running this, I re-read the file and found several mistakes I need to fix. One test has an `or True` that makes it always pass, one expects an output that doesn't match the spec semantics (`[*foo*]` is matched on raw text, so it needs a `[*foo*]` definition), and some expected HTML is missing the second paragraph produced by definition-like lines. I'll rewrite the file with corrected expectations.One more expectation is wrong: in `[*foo*]` with no matching definition, the `*` markers still form emphasis, so the literal output is `[<em>foo</em>]`. I'll correct that and run the tests.The earlier full run used `.venv/bin/pytest`, so I'll use that.All 32 new tests pass. Next I'll run the full project suite and confirm each declared acceptance example (529–573) passes individually, not just in the section run.The reference forms are implemented and every declared example in this block passes.

Summary:
- **Declared acceptance examples** (529, 541, 543, 544, 545, 555, 559, 567, 570, 571, 572, 573): all pass when run individually with the Links pattern.
- **Links section**: 87 passed, 3 failed. Before this change it was 54 passed, 36 failed. The three remaining failures (519, 522, 533) all involve image syntax (`![...]`), which is not implemented yet and is outside this block.
- **Project suite**: `.venv/bin/pytest -q` passes, 1075 tests, including 32 new ones.

Commands run:
- `python3 sources/spec_tests.py --program "$PWD/commonmark" --spec sources/spec.txt --pattern '^Links$'`
- The same command with `-n` for each declared example
- `.venv/bin/pytest -q`

I did not run the other spec sections or the unscoped `full_test.sh`, since this step declares only the Links scope. Nothing is committed.

Choices I made:
- **Shortcut fallback**: a shortcut is attempted only when no valid label follows `]`. An invalid label such as `[ ]` does not block it, so `[foo][ ]` with `foo` defined gives a link followed by literal `[ ]`. This follows the spec's "not followed by [] or a link label" wording.
- **Label source**: the `[` opener records its source index in its node attributes. That lets the shortcut label be read back as raw text, validated with the existing `parse_label`.
- **Matching and links**: matching uses `normalize_label` on the raw label. Links are built through the existing `_build_link`, so nesting rules are unchanged.

Files changed:
- `commonmark_core/inlines.py`: adds `_reference_tail` and `_text_label`, and records `bracket_pos` on `[` openers.
- `tests/test_reference_links.py`: new file with 32 tests. They compare full-document HTML output and inline node attributes.

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/inlines.py
- tests/test_reference_links.py

SUMMARY:
Implemented full, collapsed and shortcut reference links in the look-for-link procedure, after the inline form fails. Matching uses normalized raw labels and the first definition wins. Declared examples 529, 541, 543, 544, 545, 555, 559, 567, 570, 571, 572 and 573 pass. The project suite passes with 1075 tests. Links section: 87 passed, 3 failed (519, 522, 533), all image-related and outside this block.

BLOCKERS:
- Examples 519, 522 and 533 need image support (`![...]`), which is not in this block.
