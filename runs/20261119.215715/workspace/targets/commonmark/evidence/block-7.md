# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 17269
- execution id: 20261119.225207.219Z-0d80c57d

## Stories built
- Lists, list types, start numbers, and tight/loose rendering. (cont-lists) [story]
- Setext headings. (leaf-setext) [story]

## Acceptance tooling authorization
- FEATURE-SetextHeadings.md#9bca1f01-019d-5921-a396-32f1419bccce: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#6660396e-641a-561e-97c1-1dbf13dd1e1c: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#48e47ab0-5b01-5bfa-8d5b-709121d38dd4: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#299c5c23-2d07-5a3e-bf71-614d42032d06: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#d6404722-60fe-528e-b443-72f912fc0fa8: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#621bceb0-3f1a-5faf-81c8-0c978af1f257: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#501f9d9e-f5d6-5414-af73-c320e03ff14e: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#a1b2e9ec-34aa-593b-a6fa-4130dcf1201c: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#8fe7ad2f-0d4f-5d5d-9f71-49e4747018c6: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#f495b37b-bd20-52f2-857a-7b62b6d6f937: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#ce942ac2-b8c7-5e81-8cdb-ec38ceb78cfd: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#dceade65-c8bb-58c1-87bc-8908015f9132: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#16dcf8ea-d33f-5d31-9e06-1c098003c842: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#2b19fa99-5ab2-5265-a0b4-497b0ee9878d: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#3cb0a432-a678-59c9-93a1-8e1f58f45709: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#b1291f06-0005-52f8-9993-8e5bc149cb6b: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#16e3cf00-e1cb-5cfa-b226-1976a23b677a: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#669b86e2-43e6-5540-a5ee-169acc75dade: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#d2354886-0c31-5c37-83cc-4dd1d5423dfa: executable=python3; scope=test; authorization=existing Target environment
- FEATURE-SetextHeadings.md#6f4107e0-0dc1-530f-987c-a937b7e045e8: executable=python3; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Lists.md (SP 6407)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)
- implements: FEATURE-SetextHeadings.md (SP 5854)

## Build directory changes
- commonmark_core/blocks.py
- tests/test_list_items.py
- tests/test_lists.py
- tests/test_setext_headings.py

## Pre-build acceptance observation
- RED: c245968f-6261-52dc-8699-02f6df5d9c21 (FEATURE-Lists.md)
  intent: Example 308: any number of blank lines between items makes the list loose.
  return code: 1
  stdout:
    Example 308 (lines 5406-5425) Lists
    - foo
    
    - bar
    
    
    - baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>foo</p></li><li><p>bar</p></li><li><p>baz</p></li></ul>
    +<ul><li>foo</li><li>bar</li><li>baz</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '308'], returncode=1, stdout='Example 308 (lines 5406-5425) Lists\n- fo… (+250 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c245968f-6261-52dc-8699-02f6df5d9c21.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8a1128f5-9801-5619-ada2-484c3eaacfac (FEATURE-Lists.md)
  intent: Example 309: a blank line inside a deeply nested item loosens only the innermost list.
  return code: 1
  stdout:
    Example 309 (lines 5427-5449) Lists
    - foo
      - bar
        - baz
    
    
          bim
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo<ul><li>bar<ul><li><p>baz</p><p>bim</p></li></ul></li></ul></li></ul>
    +<ul><li>foo<ul><li>bar<ul><li>bazbim</li></ul></li></ul></li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '309'], returncode=1, stdout='Example 309 (lines 5427-5449) Lists\n- fo… (+300 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8a1128f5-9801-5619-ada2-484c3eaacfac.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: aba991e9-3140-52ea-8259-1268943cb297 (FEATURE-Lists.md)
  intent: Example 313: items at different indentation separated by blank lines form one loose list.
  return code: 1
  stdout:
    Example 313 (lines 5530-5548) Lists
    1. a
    
      2. b
    
       3. c
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol><li><p>a</p></li><li><p>b</p></li><li><p>c</p></li></ol>
    +<ol><li>a</li><li>b</li><li>c</li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '313'], returncode=1, stdout='Example 313 (lines 5530-5548) Lists\n1. a… (+238 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "aba991e9-3140-52ea-8259-1268943cb297.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9aba5b3f-4159-5051-a57d-7860248a9297 (FEATURE-Lists.md)
  intent: Example 315: a loose list followed by a four-space-indented line that becomes indented code.
  return code: 1
  stdout:
    Example 315 (lines 5574-5591) Lists
    1. a
    
      2. b
    
        3. c
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>a</p></li><li><p>b</p></li></ol><pre><code>3. c
    +<ol><li>a</li><li>b</li></ol><pre><code>3. c
     </code></pre>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '315'], returncode=1, stdout='Example 315 (lines 5574-5591) Lists\n1. a… (+262 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9aba5b3f-4159-5051-a57d-7860248a9297.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3d5e6431-d079-57ca-9bb2-e43476a5a276 (FEATURE-Lists.md)
  intent: Example 316: one blank line between two of the items makes the whole list loose.
  return code: 1
  stdout:
    Example 316 (lines 5597-5614) Lists
    - a
    - b
    
    - c
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>a</p></li><li><p>b</p></li><li><p>c</p></li></ul>
    +<ul><li>a</li><li>b</li><li>c</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '316'], returncode=1, stdout='Example 316 (lines 5597-5614) Lists\n- a\… (+228 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3d5e6431-d079-57ca-9bb2-e43476a5a276.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 729677a5-91ea-5a6c-bcef-e1bab614c236 (FEATURE-Lists.md)
  intent: Example 317: an empty second item with a following blank line yields a loose list.
  return code: 1
  stdout:
    Example 317 (lines 5619-5634) Lists
    * a
    *
    
    * c
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>a</p></li><li></li><li><p>c</p></li></ul>
    +<ul><li>a</li><li></li><li>c</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '317'], returncode=1, stdout='Example 317 (lines 5619-5634) Lists\n* a\… (+217 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "729677a5-91ea-5a6c-bcef-e1bab614c236.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8425f83c-ceb7-5268-a3ba-9684caa1ce29 (FEATURE-Lists.md)
  intent: Example 318: a blank line between two paragraphs inside one item makes the list loose.
  return code: 1
  stdout:
    Example 318 (lines 5641-5660) Lists
    - a
    - b
    
      c
    - d
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>a</p></li><li><p>b</p><p>c</p></li><li><p>d</p></li></ul>
    +<ul><li>a</li><li>bc</li><li>d</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '318'], returncode=1, stdout='Example 318 (lines 5641-5660) Lists\n- a\… (+242 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8425f83c-ceb7-5268-a3ba-9684caa1ce29.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: cd4e6b8c-ca81-5dec-b470-af660e969a62 (FEATURE-Lists.md)
  intent: Example 326: a fenced code block and a paragraph separated by a blank line make the list loose.
  return code: 1
  stdout:
    Example 326 (lines 5805-5819) Lists
    1. ```
       foo
       ```
    
       bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
     <ol><li><pre><code>foo
    -</code></pre><p>bar</p></li></ol>
    +</code></pre>bar</li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '326'], returncode=1, stdout='Example 326 (lines 5805-5819) Lists\n1. `… (+234 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cd4e6b8c-ca81-5dec-b470-af660e969a62.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ab2eab8a-fcce-5ef7-a765-dba8e0a6003b (FEATURE-Lists.md)
  intent: Example 327: the outer list is loose while the inner list stays tight.
  return code: 1
  stdout:
    Example 327 (lines 5824-5839) Lists
    * foo
      * bar
    
      baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>foo</p><ul><li>bar</li></ul><p>baz</p></li></ul>
    +<ul><li>foo<ul><li>bar</li></ul>baz</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '327'], returncode=1, stdout='Example 327 (lines 5824-5839) Lists\n* fo… (+241 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ab2eab8a-fcce-5ef7-a765-dba8e0a6003b.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e2eb7104-f4ae-59ed-b537-1816142c4d26 (FEATURE-Lists.md)
  intent: Example 328: a blank line between top-level items makes the outer list loose while sublists stay tight.
  return code: 1
  stdout:
    Example 328 (lines 5842-5867) Lists
    - a
      - b
      - c
    
    - d
      - e
      - f
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>a</p><ul><li>b</li><li>c</li></ul></li><li><p>d</p><ul><li>e</li><li>f</li></ul></li></ul>
    +<ul><li>a<ul><li>b</li><li>c</li></ul></li><li>d<ul><li>e</li><li>f</li></ul></li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Lists$', '--number', '328'], returncode=1, stdout='Example 328 (lines 5842-5867) Lists\n- a\… (+340 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e2eb7104-f4ae-59ed-b537-1816142c4d26.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6f3ce413-de2d-5830-9a81-534fcd109e62 (FEATURE-Lists.md)
  intent: Example 256: an ordered item holding a paragraph, indented code and a block quote is loose.
  return code: 1
  stdout:
    Example 256 (lines 4179-4198) List items
    1.  A paragraph
        with two lines.
    
            indented code
    
        > A block quote.
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>A paragraph with two lines.</p><pre><code>indented code
    +<ol><li>A paragraph with two lines.<pre><code>indented code
     </code></pre><blockquote><p>A block quote.</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '256'], returncode=1, stdout='Example 256 (lines 4179-4198) List i… (+410 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6f3ce413-de2d-5830-9a81-534fcd109e62.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9c214692-6032-59d6-a7b5-374d8c565839 (FEATURE-Lists.md)
  intent: Example 258: a paragraph indented two spaces joins the bullet item and makes it loose.
  return code: 1
  stdout:
    Example 258 (lines 4224-4235) List items
    - one
    
      two
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>one</p><p>two</p></li></ul>
    +<ul><li>onetwo</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '258'], returncode=1, stdout='Example 258 (lines 4224-4235) List i… (+200 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9c214692-6032-59d6-a7b5-374d8c565839.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 55e1b811-88ab-518f-a22c-e0cfce564e7c (FEATURE-Lists.md)
  intent: Example 260: a continuation paragraph indented six spaces under an indented marker joins the item.
  return code: 1
  stdout:
    Example 260 (lines 4251-4262) List items
     -    one
    
          two
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>one</p><p>two</p></li></ul>
    +<ul><li>onetwo</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '260'], returncode=1, stdout='Example 260 (lines 4251-4262) List i… (+208 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "55e1b811-88ab-518f-a22c-e0cfce564e7c.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b2e99894-50b5-5903-8adc-6c6e27857d5f (FEATURE-Lists.md)
  intent: Example 261: a list item inside nested block quotes takes a continuation paragraph at the correct column.
  return code: 1
  stdout:
    Example 261 (lines 4273-4288) List items
       > > 1.  one
    >>
    >>     two
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<blockquote><blockquote><ol><li><p>one</p><p>two</p></li></ol></blockquote></blockquote>
    +<blockquote><blockquote><ol><li>onetwo</li></ol></blockquote></blockquote>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '261'], returncode=1, stdout='Example 261 (lines 4273-4288) List i… (+316 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b2e99894-50b5-5903-8adc-6c6e27857d5f.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ba983c14-bf29-5aa7-98a2-42a13c98dc7d (FEATURE-Lists.md)
  intent: Example 264: an item may contain blocks separated by more than one blank line.
  return code: 1
  stdout:
    Example 264 (lines 4332-4344) List items
    - foo
    
    
      bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>foo</p><p>bar</p></li></ul>
    +<ul><li>foobar</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '264'], returncode=1, stdout='Example 264 (lines 4332-4344) List i… (+202 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ba983c14-bf29-5aa7-98a2-42a13c98dc7d.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a236fbb2-ede4-521e-a7e2-9a61d7cd3322 (FEATURE-Lists.md)
  intent: Example 265: an item containing a paragraph, fenced code, a paragraph and a block quote.
  return code: 1
  stdout:
    Example 265 (lines 4349-4371) List items
    1.  foo
    
        ```
        bar
        ```
    
        baz
    
        > bam
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>foo</p><pre><code>bar
    -</code></pre><p>baz</p><blockquote><p>bam</p></blockquote></li></ol>
    +<ol><li>foo<pre><code>bar
    +</code></pre>baz<blockquote><p>bam</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '265'], returncode=1, stdout='Example 265 (lines 4349-4371) List i… (+380 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a236fbb2-ede4-521e-a7e2-9a61d7cd3322.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4813713d-9753-5020-8779-2ade6f86a5b0 (FEATURE-Lists.md)
  intent: Example 266: indented code inside an item preserves its interior blank lines.
  return code: 1
  stdout:
    Example 266 (lines 4377-4395) List items
    - Foo
    
          bar
    
    
          baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1,4 +1,4 @@
    -<ul><li><p>Foo</p><pre><code>bar
    +<ul><li>Foo<pre><code>bar
     
     
     baz
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '266'], returncode=1, stdout='Example 266 (lines 4377-4395) List i… (+230 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4813713d-9753-5020-8779-2ade6f86a5b0.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 62bff596-3183-5e49-b0aa-86a42d343c9a (FEATURE-Lists.md)
  intent: Example 272: indented code in an item needs six spaces after a paragraph.
  return code: 1
  stdout:
    Example 272 (lines 4460-4472) List items
    - foo
    
          bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ul><li><p>foo</p><pre><code>bar
    +<ul><li>foo<pre><code>bar
     </code></pre></li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '272'], returncode=1, stdout='Example 272 (lines 4460-4472) List i… (+229 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "62bff596-3183-5e49-b0aa-86a42d343c9a.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f8289653-f919-59d2-91b8-f9830d2676df (FEATURE-Lists.md)
  intent: Example 273: indented code in an item with a two-digit marker needs eleven spaces.
  return code: 1
  stdout:
    Example 273 (lines 4477-4489) List items
      10.  foo
    
               bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol start="10"><li><p>foo</p><pre><code>bar
    +<ol start="10"><li>foo<pre><code>bar
     </code></pre></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '273'], returncode=1, stdout='Example 273 (lines 4477-4489) List i… (+261 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f8289653-f919-59d2-91b8-f9830d2676df.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: adbb837c-d3a2-5bb1-a1bb-dcc504fbfee5 (FEATURE-Lists.md)
  intent: Example 275: an item that starts with indented code needs only one space after the marker.
  return code: 1
  stdout:
    Example 275 (lines 4511-4527) List items
    1.     indented code
    
       paragraph
    
           more code
    
    --- expected HTML
    +++ actual HTML
    @@ -1,3 +1,3 @@
     <ol><li><pre><code>indented code
    -</code></pre><p>paragraph</p><pre><code>more code
    +</code></pre>paragraph<pre><code>more code
     </code></pre></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '275'], returncode=1, stdout='Example 275 (lines 4511-4527) List i… (+336 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "adbb837c-d3a2-5bb1-a1bb-dcc504fbfee5.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 53d1d3f1-b23c-5f53-9f50-f9a2e1e293ec (FEATURE-Lists.md)
  intent: Example 276: an extra space after the marker becomes a space inside the leading code block.
  return code: 1
  stdout:
    Example 276 (lines 4533-4549) List items
    1.      indented code
    
       paragraph
    
           more code
    
    --- expected HTML
    +++ actual HTML
    @@ -1,3 +1,3 @@
     <ol><li><pre><code> indented code
    -</code></pre><p>paragraph</p><pre><code>more code
    +</code></pre>paragraph<pre><code>more code
     </code></pre></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '276'], returncode=1, stdout='Example 276 (lines 4533-4549) List i… (+338 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "53d1d3f1-b23c-5f53-9f50-f9a2e1e293ec.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e5d5c8bd-cfb0-5287-b81a-00ffc5d1600b (FEATURE-Lists.md)
  intent: Example 279: removing excess indentation lets the item rule apply, giving a loose two-paragraph item.
  return code: 1
  stdout:
    Example 279 (lines 4587-4598) List items
    -  foo
    
       bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><p>foo</p><p>bar</p></li></ul>
    +<ul><li>foobar</li></ul>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '279'], returncode=1, stdout='Example 279 (lines 4587-4598) List i… (+202 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e5d5c8bd-cfb0-5287-b81a-00ffc5d1600b.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 93af28cd-9c08-5b72-868f-a9e946864575 (FEATURE-Lists.md)
  intent: Example 288: an ordered list indented one space with mixed contents.
  return code: 1
  stdout:
    Example 288 (lines 4745-4764) List items
     1.  A paragraph
         with two lines.
    
             indented code
    
         > A block quote.
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>A paragraph with two lines.</p><pre><code>indented code
    +<ol><li>A paragraph with two lines.<pre><code>indented code
     </code></pre><blockquote><p>A block quote.</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '288'], returncode=1, stdout='Example 288 (lines 4745-4764) List i… (+414 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "93af28cd-9c08-5b72-868f-a9e946864575.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: dbda74da-0675-5630-920f-9df3a7987530 (FEATURE-Lists.md)
  intent: Example 289: an ordered list indented two spaces with mixed contents.
  return code: 1
  stdout:
    Example 289 (lines 4769-4788) List items
      1.  A paragraph
          with two lines.
    
              indented code
    
          > A block quote.
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>A paragraph with two lines.</p><pre><code>indented code
    +<ol><li>A paragraph with two lines.<pre><code>indented code
     </code></pre><blockquote><p>A block quote.</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '289'], returncode=1, stdout='Example 289 (lines 4769-4788) List i… (+418 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "dbda74da-0675-5630-920f-9df3a7987530.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e8196868-bba1-5ed8-8fb5-9f980e55e1b6 (FEATURE-Lists.md)
  intent: Example 290: an ordered list indented three spaces with mixed contents.
  return code: 1
  stdout:
    Example 290 (lines 4793-4812) List items
       1.  A paragraph
           with two lines.
    
               indented code
    
           > A block quote.
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>A paragraph with two lines.</p><pre><code>indented code
    +<ol><li>A paragraph with two lines.<pre><code>indented code
     </code></pre><blockquote><p>A block quote.</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '290'], returncode=1, stdout='Example 290 (lines 4793-4812) List i… (+422 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e8196868-bba1-5ed8-8fb5-9f980e55e1b6.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: eb3c52c8-e90d-5a14-b3d2-8ad258bf6bbb (FEATURE-Lists.md)
  intent: Example 292: lazy continuation line in an indented list whose later blocks stay in the item.
  return code: 1
  stdout:
    Example 292 (lines 4847-4866) List items
      1.  A paragraph
    with two lines.
    
              indented code
    
          > A block quote.
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ol><li><p>A paragraph with two lines.</p><pre><code>indented code
    +<ol><li>A paragraph with two lines.<pre><code>indented code
     </code></pre><blockquote><p>A block quote.</p></blockquote></li></ol>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '292'], returncode=1, stdout='Example 292 (lines 4847-4866) List i… (+412 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "eb3c52c8-e90d-5a14-b3d2-8ad258bf6bbb.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9bca1f01-019d-5921-a396-32f1419bccce (FEATURE-SetextHeadings.md)
  intent: An underline of any length makes a heading, so a long dash run gives an h2 and a single equals sign gives an h1.
  return code: 1
  stdout:
    Example 83 (lines 1387-1396) Setext headings
    Foo
    -------------------------
    
    Foo
    =
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<h2>Foo</h2><h1>Foo</h1>
    +<p>Foo</p><hr><p>Foo =</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '83'], returncode=1, stdout='Example 83 (lines 1387-1396) Setext headings\nFoo\n-------------------------\n\nFoo\n=\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<h2>Foo</h2><h1>Foo</h1>\n+<p>Foo</p><hr><p>Foo =</p>\n\n0 passed, … (+47 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9bca1f01-019d-5921-a396-32f1419bccce.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 6660396e-641a-561e-97c1-1dbf13dd1e1c (FEATURE-SetextHeadings.md)
  intent: Heading text and underline may each be indented up to three spaces and need not line up with each other.
  return code: 1
  stdout:
    Example 84 (lines 1402-1415) Setext headings
       Foo
    ---
    
      Foo
    -----
    
      Foo
      ===
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<h2>Foo</h2><h2>Foo</h2><h1>Foo</h1>
    +<p>Foo</p><hr><p>Foo</p><hr><p>Foo ===</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '84'], returncode=1, stdout='Example 84 (lines 1402-1415) Setext headings\n   Foo\n---\n\n  Foo\n-----\n\n  Foo\n  ===\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<h2>Foo</h2><h2>Foo</h2><h1>Foo</h1>\n+<p>Foo</p><hr><p>Foo</p><… (+78 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6660396e-641a-561e-97c1-1dbf13dd1e1c.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 48e47ab0-5b01-5bfa-8d5b-709121d38dd4 (FEATURE-SetextHeadings.md)
  intent: Four spaces of indentation on the content line makes indented code, and the following dashes are a thematic break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 299c5c23-2d07-5a3e-bf71-614d42032d06 (FEATURE-SetextHeadings.md)
  intent: An underline with up to three leading spaces and trailing spaces still makes a heading.
  return code: 1
  stdout:
    Example 86 (lines 1439-1444) Setext headings
    Foo
       ----      
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<h2>Foo</h2>
    +<p>Foo</p><hr>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '86'], returncode=1, stdout='Example 86 (lines 1439-1444) Setext headings\nFoo\n   ----      \n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<h2>Foo</h2>\n+<p>Foo</p><hr>\n\n0 passed, 1 failed, 0 errored, 654 skipped\n', stderr=''… (+1 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "299c5c23-2d07-5a3e-bf71-614d42032d06.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): d6404722-60fe-528e-b443-72f912fc0fa8 (FEATURE-SetextHeadings.md)
  intent: An underline indented four spaces is paragraph continuation text, not an underline.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 621bceb0-3f1a-5faf-81c8-0c978af1f257 (FEATURE-SetextHeadings.md)
  intent: An underline with internal spaces is not an underline, so the text stays a paragraph or becomes a thematic break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 501f9d9e-f5d6-5414-af73-c320e03ff14e (FEATURE-SetextHeadings.md)
  intent: Trailing spaces on the content line do not create a hard break inside a heading.
  return code: 1
  stdout:
    Example 89 (lines 1476-1481) Setext headings
    Foo  
    -----
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<h2>Foo</h2>
    +<p>Foo</p><hr>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '89'], returncode=1, stdout='Example 89 (lines 1476-1481) Setext headings\nFoo  \n-----\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<h2>Foo</h2>\n+<p>Foo</p><hr>\n\n0 passed, 1 failed, 0 errored, 654 skipped\n', stderr='')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "501f9d9e-f5d6-5414-af73-c320e03ff14e.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): a1b2e9ec-34aa-593b-a6fa-4130dcf1201c (FEATURE-SetextHeadings.md)
  intent: A dash underline after a block quote line is not a lazy continuation, so it becomes a thematic break outside the quote.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 8fe7ad2f-0d4f-5d5d-9f71-49e4747018c6 (FEATURE-SetextHeadings.md)
  intent: An equals underline cannot be a lazy continuation line in a block quote and stays paragraph text.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): f495b37b-bd20-52f2-857a-7b62b6d6f937 (FEATURE-SetextHeadings.md)
  intent: A dash line after a list item is a thematic break, not a setext underline for the item's paragraph.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: ce942ac2-b8c7-5e81-8cdb-ec38ceb78cfd (FEATURE-SetextHeadings.md)
  intent: Without a blank line, a multi-line paragraph becomes the entire heading content.
  return code: 1
  stdout:
    Example 95 (lines 1555-1562) Setext headings
    Foo
    Bar
    ---
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<h2>Foo Bar</h2>
    +<p>Foo Bar</p><hr>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '95'], returncode=1, stdout='Example 95 (lines 1555-1562) Setext headings\nFoo\nBar\n---\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<h2>Foo Bar</h2>\n+<p>Foo Bar</p><hr>\n\n0 passed, 1 failed, 0 errored, 654 skipped\n', stderr… (+4 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ce942ac2-b8c7-5e81-8cdb-ec38ceb78cfd.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: dceade65-c8bb-58c1-87bc-8908015f9132 (FEATURE-SetextHeadings.md)
  intent: Setext headings and thematic breaks mix with no blank lines before or after them.
  return code: 1
  stdout:
    Example 96 (lines 1568-1580) Setext headings
    ---
    Foo
    ---
    Bar
    ---
    Baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<hr><h2>Foo</h2><h2>Bar</h2><p>Baz</p>
    +<hr><p>Foo</p><hr><p>Bar</p><hr><p>Baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '96'], returncode=1, stdout='Example 96 (lines 1568-1580) Setext headings\n---\nFoo\n---\nBar\n---\nBaz\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<hr><h2>Foo</h2><h2>Bar</h2><p>Baz</p>\n+<hr><p>Foo</p><hr><p>Bar</p><hr><p>Baz… (+65 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "dceade65-c8bb-58c1-87bc-8908015f9132.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 16dcf8ea-d33f-5d31-9e06-1c098003c842 (FEATURE-SetextHeadings.md)
  intent: A setext heading cannot be empty, so an underline after a blank line is paragraph text.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 2b19fa99-5ab2-5265-a0b4-497b0ee9878d (FEATURE-SetextHeadings.md)
  intent: Dash lines that follow a thematic break are themselves thematic breaks.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 3cb0a432-a678-59c9-93a1-8e1f58f45709 (FEATURE-SetextHeadings.md)
  intent: A list item followed by a long dash line gives a list and a thematic break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): b1291f06-0005-52f8-9993-8e5bc149cb6b (FEATURE-SetextHeadings.md)
  intent: An indented code block followed by dashes gives code and a thematic break, not a heading.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 16e3cf00-e1cb-5cfa-b226-1976a23b677a (FEATURE-SetextHeadings.md)
  intent: A block quote followed by a long dash line gives a quote and a thematic break.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- RED: 669b86e2-43e6-5540-a5ee-169acc75dade (FEATURE-SetextHeadings.md)
  intent: A blank line after the first paragraph limits the heading to the following line, leaving paragraphs on each side.
  return code: 1
  stdout:
    Example 103 (lines 1672-1682) Setext headings
    Foo
    
    bar
    ---
    baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p>Foo</p><h2>bar</h2><p>baz</p>
    +<p>Foo</p><p>bar</p><hr><p>baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', './commonmark', '--spec', 'sources/spec.txt', '--pattern', '^Setext headings$', '--number', '103'], returncode=1, stdout='Example 103 (lines 1672-1682) Setext headings\nFoo\n\nbar\n---\nbaz\n\n--- expected HTML\n+++ actual HTML\n@@ -1 +1 @@\n-<p>Foo</p><h2>bar</h2><p>baz</p>\n+<p>Foo</p><p>bar</p><hr><p>baz</p>\n\n0 passed, 1 … (+45 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "669b86e2-43e6-5540-a5ee-169acc75dade.py", line 10, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): d2354886-0c31-5c37-83cc-4dd1d5423dfa (FEATURE-SetextHeadings.md)
  intent: A thematic break surrounded by blank lines separates two paragraphs instead of forming a heading.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- GREEN (prepassed): 6f4107e0-0dc1-530f-987c-a937b7e045e8 (FEATURE-SetextHeadings.md)
  intent: A thematic break written with asterisks cannot be a setext underline, so it splits the paragraph.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: c245968f-6261-52dc-8699-02f6df5d9c21 (FEATURE-Lists.md)
  intent: Example 308: any number of blank lines between items makes the list loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8a1128f5-9801-5619-ada2-484c3eaacfac (FEATURE-Lists.md)
  intent: Example 309: a blank line inside a deeply nested item loosens only the innermost list.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: aba991e9-3140-52ea-8259-1268943cb297 (FEATURE-Lists.md)
  intent: Example 313: items at different indentation separated by blank lines form one loose list.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9aba5b3f-4159-5051-a57d-7860248a9297 (FEATURE-Lists.md)
  intent: Example 315: a loose list followed by a four-space-indented line that becomes indented code.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3d5e6431-d079-57ca-9bb2-e43476a5a276 (FEATURE-Lists.md)
  intent: Example 316: one blank line between two of the items makes the whole list loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 729677a5-91ea-5a6c-bcef-e1bab614c236 (FEATURE-Lists.md)
  intent: Example 317: an empty second item with a following blank line yields a loose list.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8425f83c-ceb7-5268-a3ba-9684caa1ce29 (FEATURE-Lists.md)
  intent: Example 318: a blank line between two paragraphs inside one item makes the list loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: cd4e6b8c-ca81-5dec-b470-af660e969a62 (FEATURE-Lists.md)
  intent: Example 326: a fenced code block and a paragraph separated by a blank line make the list loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ab2eab8a-fcce-5ef7-a765-dba8e0a6003b (FEATURE-Lists.md)
  intent: Example 327: the outer list is loose while the inner list stays tight.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e2eb7104-f4ae-59ed-b537-1816142c4d26 (FEATURE-Lists.md)
  intent: Example 328: a blank line between top-level items makes the outer list loose while sublists stay tight.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 6f3ce413-de2d-5830-9a81-534fcd109e62 (FEATURE-Lists.md)
  intent: Example 256: an ordered item holding a paragraph, indented code and a block quote is loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9c214692-6032-59d6-a7b5-374d8c565839 (FEATURE-Lists.md)
  intent: Example 258: a paragraph indented two spaces joins the bullet item and makes it loose.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 55e1b811-88ab-518f-a22c-e0cfce564e7c (FEATURE-Lists.md)
  intent: Example 260: a continuation paragraph indented six spaces under an indented marker joins the item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b2e99894-50b5-5903-8adc-6c6e27857d5f (FEATURE-Lists.md)
  intent: Example 261: a list item inside nested block quotes takes a continuation paragraph at the correct column.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ba983c14-bf29-5aa7-98a2-42a13c98dc7d (FEATURE-Lists.md)
  intent: Example 264: an item may contain blocks separated by more than one blank line.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a236fbb2-ede4-521e-a7e2-9a61d7cd3322 (FEATURE-Lists.md)
  intent: Example 265: an item containing a paragraph, fenced code, a paragraph and a block quote.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4813713d-9753-5020-8779-2ade6f86a5b0 (FEATURE-Lists.md)
  intent: Example 266: indented code inside an item preserves its interior blank lines.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 62bff596-3183-5e49-b0aa-86a42d343c9a (FEATURE-Lists.md)
  intent: Example 272: indented code in an item needs six spaces after a paragraph.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f8289653-f919-59d2-91b8-f9830d2676df (FEATURE-Lists.md)
  intent: Example 273: indented code in an item with a two-digit marker needs eleven spaces.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: adbb837c-d3a2-5bb1-a1bb-dcc504fbfee5 (FEATURE-Lists.md)
  intent: Example 275: an item that starts with indented code needs only one space after the marker.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 53d1d3f1-b23c-5f53-9f50-f9a2e1e293ec (FEATURE-Lists.md)
  intent: Example 276: an extra space after the marker becomes a space inside the leading code block.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e5d5c8bd-cfb0-5287-b81a-00ffc5d1600b (FEATURE-Lists.md)
  intent: Example 279: removing excess indentation lets the item rule apply, giving a loose two-paragraph item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 93af28cd-9c08-5b72-868f-a9e946864575 (FEATURE-Lists.md)
  intent: Example 288: an ordered list indented one space with mixed contents.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: dbda74da-0675-5630-920f-9df3a7987530 (FEATURE-Lists.md)
  intent: Example 289: an ordered list indented two spaces with mixed contents.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e8196868-bba1-5ed8-8fb5-9f980e55e1b6 (FEATURE-Lists.md)
  intent: Example 290: an ordered list indented three spaces with mixed contents.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: eb3c52c8-e90d-5a14-b3d2-8ad258bf6bbb (FEATURE-Lists.md)
  intent: Example 292: lazy continuation line in an indented list whose later blocks stay in the item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9bca1f01-019d-5921-a396-32f1419bccce (FEATURE-SetextHeadings.md)
  intent: An underline of any length makes a heading, so a long dash run gives an h2 and a single equals sign gives an h1.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 6660396e-641a-561e-97c1-1dbf13dd1e1c (FEATURE-SetextHeadings.md)
  intent: Heading text and underline may each be indented up to three spaces and need not line up with each other.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 48e47ab0-5b01-5bfa-8d5b-709121d38dd4 (FEATURE-SetextHeadings.md)
  intent: Four spaces of indentation on the content line makes indented code, and the following dashes are a thematic break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 299c5c23-2d07-5a3e-bf71-614d42032d06 (FEATURE-SetextHeadings.md)
  intent: An underline with up to three leading spaces and trailing spaces still makes a heading.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d6404722-60fe-528e-b443-72f912fc0fa8 (FEATURE-SetextHeadings.md)
  intent: An underline indented four spaces is paragraph continuation text, not an underline.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 621bceb0-3f1a-5faf-81c8-0c978af1f257 (FEATURE-SetextHeadings.md)
  intent: An underline with internal spaces is not an underline, so the text stays a paragraph or becomes a thematic break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 501f9d9e-f5d6-5414-af73-c320e03ff14e (FEATURE-SetextHeadings.md)
  intent: Trailing spaces on the content line do not create a hard break inside a heading.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a1b2e9ec-34aa-593b-a6fa-4130dcf1201c (FEATURE-SetextHeadings.md)
  intent: A dash underline after a block quote line is not a lazy continuation, so it becomes a thematic break outside the quote.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 8fe7ad2f-0d4f-5d5d-9f71-49e4747018c6 (FEATURE-SetextHeadings.md)
  intent: An equals underline cannot be a lazy continuation line in a block quote and stays paragraph text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f495b37b-bd20-52f2-857a-7b62b6d6f937 (FEATURE-SetextHeadings.md)
  intent: A dash line after a list item is a thematic break, not a setext underline for the item's paragraph.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ce942ac2-b8c7-5e81-8cdb-ec38ceb78cfd (FEATURE-SetextHeadings.md)
  intent: Without a blank line, a multi-line paragraph becomes the entire heading content.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: dceade65-c8bb-58c1-87bc-8908015f9132 (FEATURE-SetextHeadings.md)
  intent: Setext headings and thematic breaks mix with no blank lines before or after them.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 16dcf8ea-d33f-5d31-9e06-1c098003c842 (FEATURE-SetextHeadings.md)
  intent: A setext heading cannot be empty, so an underline after a blank line is paragraph text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2b19fa99-5ab2-5265-a0b4-497b0ee9878d (FEATURE-SetextHeadings.md)
  intent: Dash lines that follow a thematic break are themselves thematic breaks.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 3cb0a432-a678-59c9-93a1-8e1f58f45709 (FEATURE-SetextHeadings.md)
  intent: A list item followed by a long dash line gives a list and a thematic break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b1291f06-0005-52f8-9993-8e5bc149cb6b (FEATURE-SetextHeadings.md)
  intent: An indented code block followed by dashes gives code and a thematic break, not a heading.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 16e3cf00-e1cb-5cfa-b226-1976a23b677a (FEATURE-SetextHeadings.md)
  intent: A block quote followed by a long dash line gives a quote and a thematic break.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 669b86e2-43e6-5540-a5ee-169acc75dade (FEATURE-SetextHeadings.md)
  intent: A blank line after the first paragraph limits the heading to the following line, leaving paragraphs on each side.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d2354886-0c31-5c37-83cc-4dd1d5423dfa (FEATURE-SetextHeadings.md)
  intent: A thematic break surrounded by blank lines separates two paragraphs instead of forming a heading.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 6f4107e0-0dc1-530f-987c-a937b7e045e8 (FEATURE-SetextHeadings.md)
  intent: A thematic break written with asterisks cannot be a setext underline, so it splits the paragraph.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application files.The block parser is large, so I'll read it in full, along with the renderer and the current test baseline.Baseline: 623 unit tests pass. The full conformance run fails 357 cases, which is expected because the inline stories aren't built yet. Neither lists looseness nor setext headings exist in the code yet. Next I'll check the baseline for this block's scoped spec sections and look for existing `tight` usage in tests.Scoped baselines: Lists 13 pass / 13 fail, Setext 13 pass / 14 fail. Before writing the looseness logic I want to confirm the spec's expected output for the nested-blank cases (examples 327 and 328).The spec confirms the rule I need: in example 327 the blank line loosens only the outer list, and in 328 only the outer list loosens because the blank sits before a sibling item. I've worked out the approach:

- **Lists:** track, per list item, whether the last line matched by it was blank. A new sibling item after a flagged item, or a new child after a flagged item, marks the list loose. Blank lines inside fenced code clear the flag.
- **Setext:** when the matched open paragraph sees a valid `=`/`-` underline, convert it to a heading, extracting reference definitions first and falling through if nothing remains.

I'll make the edits to `blocks.py` now, starting with the setext regex and helper.Next, the parser state, `feed`, and the setext hook in `_open_blocks`.Now the list-item and child-append looseness checks, and the paragraph close/heading conversion.Before running anything, I'll confirm `parse_reference_definitions` returns the shape I'm relying on (a list plus trimmed remaining text).Unit tests still pass (623). Lists went from 13 to 24 passing, Setext from 13 to 22, and List items is now fully green. I need to see the remaining failures, and I also want a baseline for Link reference definitions, which I didn't capture before the change.Setext's remaining failures (80, 81, 82, 102, 106) all need inline parsing. The spec file scopes them to the inline story, and none is in this block's acceptance list. The two Lists failures are real logic gaps:

- **317:** a blank line that closes an empty bullet item has to count as that item ending in a blank line.
- **322:** a blank line inside a block quote, which sits inside an item, must not count. This matches the spec's exclusion for block quotes.

I'll fix both in `feed`.Now I'll rerun the unit tests and scoped sections, and compare Link reference definitions and other sections against the committed HEAD. I'll export HEAD into a temp directory so the working tree isn't touched.Lists is now 26/26 and Thematic breaks improved from 17 to 18 with no regressions. Two unit tests now fail, though, so I'll look at those.These two tests were written by the earlier block and assert `-\n\n- b` renders tight. My fix makes it loose, and the two rules conflict, so I need to resolve that against the spec rather than guess. I'll read example 317's exact input and look for any spec example with an empty item followed by a blank line.Example 317's input is `* a / * / (blank) / * c`, and its expected output is loose. That is the same structure as `-\n\n- b`: an empty item, a blank line, then a sibling item. The spec's rule that items separated by a blank line make the list loose applies to both, so the earlier block's two tight expectations were wrong. I'll update those two assertions to the loose output and call this out in my summary. Spec examples in the List items section all still pass.Now I'll add the project tests for this block. There are none yet for Lists tightness or setext headings, so I'm creating `tests/test_lists.py` and `tests/test_setext_headings.py`. Each test calls `markdown_to_html` or `parse_blocks` and compares the returned value.One test name in that file doesn't match its input: `- a\n- b\n\n  c` makes the whole list loose, so no item is tight. I'll rename it to say what it checks.Now I'll run the full unit suite, plus the scoped spec sections again, to check the new tests against the implementation.The failing test had a wrong expectation on my side. `- -` is a list marker, not an underline, and CommonMark renders it as a list, so the implementation's output is right. I'll replace that case with `--- -`, which is not an underline (it has an internal space) but is a thematic break.Every declared acceptance example for this block passes, and all 671 unit tests pass. Before finishing I'll remove the temporary HEAD export I created in `/tmp`, which is outside the authorized build directory, and confirm exactly which files changed.RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/blocks.py
- tests/test_list_items.py
- tests/test_lists.py
- tests/test_setext_headings.py

SUMMARY:
Both stories in this block are implemented, and every declared acceptance example for them passes.

- **Lists (cont-lists):** Each list item now tracks whether the last line it matched was blank. A blank line that separates two items, or two children of one item, makes the list loose. Blank lines inside fenced code and inside block quotes do not count. The renderer already handled `<p>` tags and `<ol start>`, so only the tightness detection was missing. Scoped run of `^Lists$`: 26/26 pass. `^List items$`: 48/48.
- **Setext headings (leaf-setext):** An `=` or `-` underline that continues the open paragraph's container converts that paragraph into an `h1` or `h2`. Link reference definitions are extracted first. If nothing remains, the underline is treated as ordinary text or a thematic break. Scoped run of `^Setext headings$`: 22/27 pass. The 5 failures (examples 80, 81, 82, 102, 106) need inline parsing, which the spec assigns to the later inline story.
- **Unit tests:** 671 pass with `.venv/bin/pytest -q`. The two new test files cover tight and loose rendering and setext behavior, using exact HTML output and parsed block trees.
- **Conformance:** I ran only scoped sections, as the acceptance criteria require. I did not run the unscoped `full_test.sh`. `Thematic breaks` went from 17 to 18 passing with no regressions. `Link reference definitions` and `Paragraphs` are unchanged.

Choices I made that you should review:
1. **Changed two earlier tests.** `test_list_items.py` asserted that `-\n\n- b` renders tight. Spec example 317 has the same shape (empty item, blank line, sibling) and renders loose, so I changed both expectations to loose. These were earlier-block tests rather than declared acceptance criteria, but they are an intentional behavior change.
2. **Definition-only paragraph and looseness.** Following the feature text, a blank line after a paragraph that held only link definitions still counts toward looseness, even though that paragraph produces no block.
3. **Scope of the blank-line rule.** I followed the spec and the feature text for the cases above. Where the feature text was silent, I followed the spec's example outputs.

BLOCKERS:
- None for this block. The remaining setext failures belong to the inline story.

<blueprint-decisions>
[{"spec":"FEATURE-Lists.md","severity":"Material","subject":"Empty list item followed by a blank line and a sibling item","decision":"Changed the existing expectation for '-\\n\\n- b' from tight to loose, matching spec example 317, which has the same structure. Two assertions in tests/test_list_items.py were updated. Is that acceptable, or should the earlier tight expectation be kept?"},{"spec":"FEATURE-Lists.md","severity":"Low","subject":"Blank line after a definitions-only paragraph inside an item","decision":"Implemented the feature text literally: the blank line counts toward looseness even though the definition paragraph produces no block. '- [a]: /u' followed by a blank line and '  b' renders loose."}]
</blueprint-decisions>
