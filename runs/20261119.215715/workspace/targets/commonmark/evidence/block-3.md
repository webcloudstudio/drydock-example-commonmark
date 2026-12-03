# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 11147
- execution id: 20261119.222652.053Z-62904a93

## Stories built
- Block parser core: paragraphs, blank lines, and the HTML paragraph rendering path. (leaf-paragraphs) [story]
- Backslash escapes. (inl-002) [story]
- Entity and numeric character references with the full HTML5 entity set. (inl-003) [story]

## Acceptance tooling authorization
- FEATURE-Paragraphs.md#8f474fd8-deea-5715-8be5-a24162b9e89a: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#a6145e82-7f53-5b2a-84f3-9a8a87697522: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#8665dfc4-8c0e-5461-a506-bf99f4500ca6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#138b86da-ec8a-56f4-9f09-c7e099b0f128: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#f6a5b316-c68c-5e34-9c3d-50dbe9313a48: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#9a9e3e8e-8377-5be9-8b69-40c07c9e7828: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-Paragraphs.md#8e703e2f-7607-5ef5-80ea-3c53dc5ada66: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Paragraphs.md (SP 2555)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)
- implements: FEATURE-BackslashEscapes.md (SP 1462)
- implements: FEATURE-Entities.md (SP 1915)

## Build directory changes
- commonmark_core/blocks.py
- commonmark_core/entities.py
- commonmark_core/escapes.py
- commonmark_core/render.py
- tests/test_blocks.py
- tests/test_entities.py
- tests/test_escapes.py
- tests/test_launcher.py
- tests/test_render_paragraphs.py

## Pre-build acceptance observation
- RED: e30f59a6-27e9-5150-a68d-16560335562c (FEATURE-Entities.md)
  intent: Every semicolon-terminated HTML5 entity name, including multi-code-point ones, decodes to its table value with the correct end index.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "e30f59a6-27e9-5150-a68d-16560335562c.py", line 2, in <module>
        from commonmark_core import entities
    ImportError: cannot import name 'entities' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: 24001ac1-9173-5199-a582-bd42835095d5 (FEATURE-Entities.md)
  intent: Names without a trailing semicolon, and names not in the table, are not decoded.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "24001ac1-9173-5199-a582-bd42835095d5.py", line 2, in <module>
        from commonmark_core import entities
    ImportError: cannot import name 'entities' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: 6a6d8722-5eb0-50fe-83eb-68e12fd1188b (FEATURE-Entities.md)
  intent: Decimal and hexadecimal references with valid code points decode to the matching character, including uppercase X.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "6a6d8722-5eb0-50fe-83eb-68e12fd1188b.py", line 1, in <module>
        from commonmark_core import entities
    ImportError: cannot import name 'entities' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: c71b32d1-783d-5216-90b4-00ec8a0b9d65 (FEATURE-Entities.md)
  intent: Zero, surrogate and out-of-range code points become U+FFFD, while over-long or empty digit strings stay literal.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c71b32d1-783d-5216-90b4-00ec8a0b9d65.py", line 1, in <module>
        from commonmark_core import entities
    ImportError: cannot import name 'entities' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: db5d68a3-fc06-5c86-89fe-7186b84b2d53 (FEATURE-Entities.md)
  intent: The string-level helper replaces valid references and leaves invalid ones untouched.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "db5d68a3-fc06-5c86-89fe-7186b84b2d53.py", line 2, in <module>
        from commonmark_core import entities
    ImportError: cannot import name 'entities' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: 8f474fd8-deea-5715-8be5-a24162b9e89a (FEATURE-Paragraphs.md)
  intent: Blank lines separate paragraphs, and each paragraph's raw text has leading whitespace removed per line and trailing whitespace removed at the end.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      doc = Document(type='document', children=[], parent=None, is_open=True, raw_text=None, attrs={}, refmap={})
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8f474fd8-deea-5715-8be5-a24162b9e89a.py", line 9, in <module>
        assert [child.type for child in doc.children] == ["paragraph", "paragraph"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a6145e82-7f53-5b2a-84f3-9a8a87697522 (FEATURE-Paragraphs.md)
  intent: Two paragraphs separated by one blank line render as two paragraphs (Paragraphs example 221).
  return code: 1
  stdout:
    Example 221 (lines 3547-3554) Paragraphs
    aaa
    
    bbb
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa</p><p>bbb</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+338 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a6145e82-7f53-5b2a-84f3-9a8a87697522.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8665dfc4-8c0e-5461-a506-bf99f4500ca6 (FEATURE-Paragraphs.md)
  intent: Paragraphs may span several lines but not blank lines (Paragraphs example 222).
  return code: 1
  stdout:
    Example 222 (lines 3559-3570) Paragraphs
    aaa
    bbb
    
    ccc
    ddd
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa bbb</p><p>ccc ddd</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+356 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8665dfc4-8c0e-5461-a506-bf99f4500ca6.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 138b86da-ec8a-56f4-9f09-c7e099b0f128 (FEATURE-Paragraphs.md)
  intent: Multiple blank lines between paragraphs have no effect (Paragraphs example 223).
  return code: 1
  stdout:
    Example 223 (lines 3575-3583) Paragraphs
    aaa
    
    
    bbb
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa</p><p>bbb</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+340 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "138b86da-ec8a-56f4-9f09-c7e099b0f128.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f6a5b316-c68c-5e34-9c3d-50dbe9313a48 (FEATURE-Paragraphs.md)
  intent: Leading spaces of paragraph lines are skipped (Paragraphs example 224).
  return code: 1
  stdout:
    Example 224 (lines 3588-3594) Paragraphs
      aaa
     bbb
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa bbb</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+333 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f6a5b316-c68c-5e34-9c3d-50dbe9313a48.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9a9e3e8e-8377-5be9-8b69-40c07c9e7828 (FEATURE-Paragraphs.md)
  intent: Continuation lines may be indented any amount and the indentation is removed (Paragraphs example 225).
  return code: 1
  stdout:
    Example 225 (lines 3600-3608) Paragraphs
    aaa
                 bbb
                                           ccc
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa bbb ccc</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+391 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9a9e3e8e-8377-5be9-8b69-40c07c9e7828.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8e703e2f-7607-5ef5-80ea-3c53dc5ada66 (FEATURE-Paragraphs.md)
  intent: A first line indented three spaces is still a paragraph (Paragraphs example 226).
  return code: 1
  stdout:
    Example 226 (lines 3614-3620) Paragraphs
       aaa
    bbb
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>aaa bbb</p>
    +
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+333 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8e703e2f-7607-5ef5-80ea-3c53dc5ada66.py", line 8, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b19c08bc-d981-5919-877e-561efaf43ceb (FEATURE-BackslashEscapes.md)
  intent: Every ASCII punctuation character preceded by a backslash unescapes to itself.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "b19c08bc-d981-5919-877e-561efaf43ceb.py", line 2, in <module>
        from commonmark_core import escapes
    ImportError: cannot import name 'escapes' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: ebc97812-f10f-5b70-8d69-f8be9a67634d (FEATURE-BackslashEscapes.md)
  intent: A backslash before a letter, digit, space, or tab stays a literal backslash, as does a trailing backslash.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "ebc97812-f10f-5b70-8d69-f8be9a67634d.py", line 2, in <module>
        from commonmark_core import escapes
    ImportError: cannot import name 'escapes' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: 9f2c67a7-7604-51e4-bdae-d5f052496f90 (FEATURE-BackslashEscapes.md)
  intent: An escaped backslash yields one backslash and does not escape the next character.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "9f2c67a7-7604-51e4-bdae-d5f052496f90.py", line 1, in <module>
        from commonmark_core import escapes
    ImportError: cannot import name 'escapes' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: b9e5b41c-2fd8-534a-ab55-d3bd42196245 (FEATURE-BackslashEscapes.md)
  intent: Escapes are applied inside longer text and text without backslashes is unchanged.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "b9e5b41c-2fd8-534a-ab55-d3bd42196245.py", line 1, in <module>
        from commonmark_core import escapes
    ImportError: cannot import name 'escapes' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)
- RED: 2e25617b-b2a5-522b-92d5-9d15c304970e (FEATURE-BackslashEscapes.md)
  intent: is_escaped reports escaped punctuation by counting the backslash run before a position.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "2e25617b-b2a5-522b-92d5-9d15c304970e.py", line 1, in <module>
        from commonmark_core import escapes
    ImportError: cannot import name 'escapes' from 'commonmark_core' (/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark_core/__init__.py)

## Post-build programmatic acceptance
- PASS: e30f59a6-27e9-5150-a68d-16560335562c (FEATURE-Entities.md)
  intent: Every semicolon-terminated HTML5 entity name, including multi-code-point ones, decodes to its table value with the correct end index.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    2125 entities checked
- PASS: 24001ac1-9173-5199-a582-bd42835095d5 (FEATURE-Entities.md)
  intent: Names without a trailing semicolon, and names not in the table, are not decoded.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6a6d8722-5eb0-50fe-83eb-68e12fd1188b (FEATURE-Entities.md)
  intent: Decimal and hexadecimal references with valid code points decode to the matching character, including uppercase X.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c71b32d1-783d-5216-90b4-00ec8a0b9d65 (FEATURE-Entities.md)
  intent: Zero, surrogate and out-of-range code points become U+FFFD, while over-long or empty digit strings stay literal.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: db5d68a3-fc06-5c86-89fe-7186b84b2d53 (FEATURE-Entities.md)
  intent: The string-level helper replaces valid references and leaves invalid ones untouched.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8f474fd8-deea-5715-8be5-a24162b9e89a (FEATURE-Paragraphs.md)
  intent: Blank lines separate paragraphs, and each paragraph's raw text has leading whitespace removed per line and trailing whitespace removed at the end.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a6145e82-7f53-5b2a-84f3-9a8a87697522 (FEATURE-Paragraphs.md)
  intent: Two paragraphs separated by one blank line render as two paragraphs (Paragraphs example 221).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8665dfc4-8c0e-5461-a506-bf99f4500ca6 (FEATURE-Paragraphs.md)
  intent: Paragraphs may span several lines but not blank lines (Paragraphs example 222).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 138b86da-ec8a-56f4-9f09-c7e099b0f128 (FEATURE-Paragraphs.md)
  intent: Multiple blank lines between paragraphs have no effect (Paragraphs example 223).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f6a5b316-c68c-5e34-9c3d-50dbe9313a48 (FEATURE-Paragraphs.md)
  intent: Leading spaces of paragraph lines are skipped (Paragraphs example 224).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9a9e3e8e-8377-5be9-8b69-40c07c9e7828 (FEATURE-Paragraphs.md)
  intent: Continuation lines may be indented any amount and the indentation is removed (Paragraphs example 225).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8e703e2f-7607-5ef5-80ea-3c53dc5ada66 (FEATURE-Paragraphs.md)
  intent: A first line indented three spaces is still a paragraph (Paragraphs example 226).
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b19c08bc-d981-5919-877e-561efaf43ceb (FEATURE-BackslashEscapes.md)
  intent: Every ASCII punctuation character preceded by a backslash unescapes to itself.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: ebc97812-f10f-5b70-8d69-f8be9a67634d (FEATURE-BackslashEscapes.md)
  intent: A backslash before a letter, digit, space, or tab stays a literal backslash, as does a trailing backslash.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f2c67a7-7604-51e4-bdae-d5f052496f90 (FEATURE-BackslashEscapes.md)
  intent: An escaped backslash yields one backslash and does not escape the next character.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b9e5b41c-2fd8-534a-ab55-d3bd42196245 (FEATURE-BackslashEscapes.md)
  intent: Escapes are applied inside longer text and text without backslashes is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 2e25617b-b2a5-522b-92d5-9d15c304970e (FEATURE-BackslashEscapes.md)
  intent: is_escaped reports escaped punctuation by counting the backslash run before a position.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory to see what already exists.The application already has the block-1 and block-2 files. I'll read the current contents before changing anything.The package is a pass-through skeleton: `parse_blocks` returns an empty document and `render_html` returns `""`. One existing test, `test_launcher_accepts_utf8_input_and_exits_zero`, asserts that empty output. Paragraph rendering changes that behavior, so that test will need updating. I'll read the files I'm about to overwrite so the edits go through.Now I'll implement the block engine. Paragraph lines are collected while the leaf is open and finalized into `raw_text` when a blank line or end of input closes it. The loop is ordered as container matching, then block starts, then remaining text, with empty hook points for later stories.Next, the two standalone helper modules: `escapes` and `entities`.Now I'll update the one existing test that pinned the old pass-through output, and add tests for the new behavior.One of my malformed-input cases is wrong: `&#x1F;x` is a valid reference (`&#x1F;` followed by literal `x`), so it doesn't belong in the malformed list. I'll remove it, then run the full suite.All 290 tests pass. Next I'll run the declared acceptance checks myself: the Python assertions for the paragraph, escape, and entity specs, and the scoped conformance examples for Paragraphs 221–226.The `-I` flag I added dropped the script directory from `sys.path`, so `spec_tests.py` couldn't import its sibling `cmark` module. That's my invocation error, not the code. The Python assertions passed, which covered all 2,125 named entities. I'll rerun the scoped examples without `-I`, the way the acceptance check invokes them.All six scoped examples pass. I'll confirm the set of changed files before I report.The block parser now builds paragraphs and renders them, and the escapes and entities helpers are in place. The 290-test pytest suite passes, and the declared acceptance checks and scoped Paragraphs examples 221–226 all pass when I run them.

**What changed**
- `commonmark_core/blocks.py`: the line loop runs container matching, then block starts, then remaining text. Blank lines close the open paragraph. `raw_text` is each line with leading spaces and tabs removed, joined by `\n`, with trailing spaces and tabs removed from the whole paragraph. Interior trailing spaces are kept so hard breaks work later. Empty `_BLOCK_STARTS` hooks are in place for later stories.
- `commonmark_core/render.py`: paragraphs render as `<p>` + escaped text + `</p>\n`. Other block types return nothing until their stories land.
- `commonmark_core/escapes.py` (new): `unescape_backslashes` and `is_escaped`.
- `commonmark_core/entities.py` (new): `decode_entity_at` and `unescape_entities`, using `html.entities.html5`. Numeric references follow the 1–7 decimal and 1–6 hex digit limits, and invalid code points become U+FFFD.
- Tests: `test_blocks.py`, `test_render_paragraphs.py`, `test_escapes.py`, `test_entities.py` (new). I also updated one existing assertion in `tests/test_launcher.py`. It expected empty output for `héllo`, which was the old pass-through behavior. It now expects `<p>héllo</p>\n`.

**Verification run**
- `.venv/bin/pytest -q`: 290 passed.
- Declared Python assertions for paragraphs, escapes, and entities: all passed, including all 2,125 semicolon-terminated HTML5 entity names.
- `sources/spec_tests.py --pattern Paragraphs --number` for 221 through 226: each exits 0 with 1 passed, 0 failed.
- I did not run `sh sources/full_test.sh`, because this story is scoped and the full suite belongs to later blocks.

**Decision made**
- A first line indented four or more spaces is treated as paragraph text with its leading whitespace stripped. Indented code is a later story and should register its block start ahead of this path.

Nothing was committed, per the operating contract.

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/blocks.py
- commonmark_core/render.py
- commonmark_core/escapes.py
- commonmark_core/entities.py
- tests/test_launcher.py
- tests/test_blocks.py
- tests/test_render_paragraphs.py
- tests/test_escapes.py
- tests/test_entities.py

SUMMARY:
Implemented the paragraph block engine with blank-line closing and the `<p>` rendering path. Added the `escapes` and `entities` modules. Pytest passes (290). The declared Python acceptance assertions pass. Scoped conformance examples Paragraphs 221–226 pass. One existing launcher test was updated because it asserted the old pass-through output.

<blueprint-decisions>
[{"spec":"FEATURE-Paragraphs.md","severity":"Low","subject":"First line indented four or more spaces","decision":"Indented code is gated by a later story, so a paragraph-starting line indented four or more spaces is treated as paragraph text with its leading whitespace removed. The later indented-code story should register its block start ahead of this path. Is that acceptable?"}]
</blueprint-decisions>
