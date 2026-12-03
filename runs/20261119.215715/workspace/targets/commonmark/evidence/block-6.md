# Evidence: Block 6 · Service (block-6)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 10687
- execution id: 20261119.224320.700Z-4e1be399

## Stories built
- List items: indentation rules, blank-line starts, lazy continuation. (cont-list-items) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-ListItems.md (SP 5909)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/blocks.py
- commonmark_core/render.py
- tests/test_list_items.py

## Pre-build acceptance observation
- RED: 45cbef4c-2255-56ff-ab1f-6dd24b70b280 (FEATURE-ListItems.md)
  intent: Example 257: a paragraph indented one space under a bullet is outside the item.
  return code: 1
  stdout:
    Example 257 (lines 4212-4221) List items
    - one
    
     two
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>one</li></ul><p>two</p>
    +<p>- one</p><p>two</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '257'], returncode=1, stdout='Example 257 (lines 4212-4221) List i… (+190 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "45cbef4c-2255-56ff-ab1f-6dd24b70b280.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 064cf7fb-7f6e-5be0-a01d-40dba637fbe5 (FEATURE-ListItems.md)
  intent: Example 259: content indented five columns after a wide-gap marker is an indented code block.
  return code: 1
  stdout:
    Example 259 (lines 4238-4248) List items
     -    one
    
         two
    
    --- expected HTML
    +++ actual HTML
    @@ -1,2 +1,2 @@
    -<ul><li>one</li></ul><pre><code> two
    +<p>- one</p><pre><code> two
     </code></pre>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '259'], returncode=1, stdout='Example 259 (lines 4238-4248) List i… (+228 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "064cf7fb-7f6e-5be0-a01d-40dba637fbe5.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4d3249f3-aa62-5887-9f94-d26da3a2d6ba (FEATURE-ListItems.md)
  intent: Example 262: a paragraph not indented past the block quote marker is outside the list item.
  return code: 1
  stdout:
    Example 262 (lines 4300-4313) List items
    >>- one
    >>
      >  > two
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<blockquote><blockquote><ul><li>one</li></ul><p>two</p></blockquote></blockquote>
    +<blockquote><blockquote><p>- one</p><p>two</p></blockquote></blockquote>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '262'], returncode=1, stdout='Example 262 (lines 4300-4313) List i… (+300 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4d3249f3-aa62-5887-9f94-d26da3a2d6ba.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 90b734f9-12f5-56b5-a17a-24628346c4d6 (FEATURE-ListItems.md)
  intent: Example 267: a nine-digit start number is accepted and rendered as the start attribute.
  return code: 1
  stdout:
    Example 267 (lines 4399-4405) List items
    123456789. ok
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol start="123456789"><li>ok</li></ol>
    +<p>123456789. ok</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '267'], returncode=1, stdout='Example 267 (lines 4399-4405) List i… (+195 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "90b734f9-12f5-56b5-a17a-24628346c4d6.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 37d112fd-fdd1-5d3c-b111-4562ddd221d8 (FEATURE-ListItems.md)
  intent: Example 269: start number 0 is a valid ordered list start.
  return code: 1
  stdout:
    Example 269 (lines 4417-4423) List items
    0. ok
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol start="0"><li>ok</li></ol>
    +<p>0. ok</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '269'], returncode=1, stdout='Example 269 (lines 4417-4423) List i… (+171 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "37d112fd-fdd1-5d3c-b111-4562ddd221d8.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a8c4babd-1ff9-589c-9269-eafff0cc8391 (FEATURE-ListItems.md)
  intent: Example 270: leading zeros in the start number are dropped in the start attribute.
  return code: 1
  stdout:
    Example 270 (lines 4426-4432) List items
    003. ok
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol start="3"><li>ok</li></ol>
    +<p>003. ok</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '270'], returncode=1, stdout='Example 270 (lines 4426-4432) List i… (+175 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a8c4babd-1ff9-589c-9269-eafff0cc8391.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b10813bc-58ef-51b7-aef6-a281a8f03a3f (FEATURE-ListItems.md)
  intent: Example 278: a less-indented paragraph after a wide-gap item ends the item.
  return code: 1
  stdout:
    Example 278 (lines 4570-4579) List items
    -    foo
    
      bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo</li></ul><p>bar</p>
    +<p>- foo</p><p>bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '278'], returncode=1, stdout='Example 278 (lines 4570-4579) List i… (+194 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b10813bc-58ef-51b7-aef6-a281a8f03a3f.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2584c02d-36af-5235-a97e-f205da3ae549 (FEATURE-ListItems.md)
  intent: Example 280: items starting with a blank line take their content from the following indented lines.
  return code: 1
  stdout:
    Example 280 (lines 4614-4635) List items
    -
      foo
    -
      ```
      bar
      ```
    -
          baz
    
    --- expected HTML
    +++ actual HTML
    @@ -1,3 +1,2 @@
    -<ul><li>foo</li><li><pre><code>bar
    -</code></pre></li><li><pre><code>baz
    -</code></pre></li></ul>
    +<p>- foo -</p><pre><code>bar
    +</code></pre><p>- baz</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '280'], returncode=1, stdout='Example 280 (lines 4614-4635) List i… (+329 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2584c02d-36af-5235-a97e-f205da3ae549.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b2b25353-dc11-53bd-8a28-1d28795a9284 (FEATURE-ListItems.md)
  intent: Example 281: spaces after a marker on a blank-start item do not change the required indentation.
  return code: 1
  stdout:
    Example 281 (lines 4640-4647) List items
    -   
      foo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo</li></ul>
    +<p>- foo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '281'], returncode=1, stdout='Example 281 (lines 4640-4647) List i… (+168 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b2b25353-dc11-53bd-8a28-1d28795a9284.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7c6f4305-1514-5cdc-a802-0dc972ec8a12 (FEATURE-ListItems.md)
  intent: Example 282: an item may begin with at most one blank line.
  return code: 1
  stdout:
    Example 282 (lines 4654-4663) List items
    -
    
      foo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li></li></ul><p>foo</p>
    +<p>-</p><p>foo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '282'], returncode=1, stdout='Example 282 (lines 4654-4663) List i… (+180 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7c6f4305-1514-5cdc-a802-0dc972ec8a12.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 5ca2acff-b222-5651-b7e5-5df6b6e5aa9b (FEATURE-ListItems.md)
  intent: Example 283: an empty bullet item between two items renders an empty li.
  return code: 1
  stdout:
    Example 283 (lines 4668-4678) List items
    - foo
    -
    - bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo</li><li></li><li>bar</li></ul>
    +<p>- foo - - bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '283'], returncode=1, stdout='Example 283 (lines 4668-4678) List i… (+201 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5ca2acff-b222-5651-b7e5-5df6b6e5aa9b.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 00935c94-14e8-5977-8f2b-e51399445054 (FEATURE-ListItems.md)
  intent: Example 284: spaces after the marker of an empty item do not matter.
  return code: 1
  stdout:
    Example 284 (lines 4683-4693) List items
    - foo
    -   
    - bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo</li><li></li><li>bar</li></ul>
    +<p>- foo - - bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '284'], returncode=1, stdout='Example 284 (lines 4683-4693) List i… (+204 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "00935c94-14e8-5977-8f2b-e51399445054.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ae5a8f7b-bc96-51e3-beb8-1971f6000fbb (FEATURE-ListItems.md)
  intent: Example 285: an empty ordered list item between two items.
  return code: 1
  stdout:
    Example 285 (lines 4698-4708) List items
    1. foo
    2.
    3. bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol><li>foo</li><li></li><li>bar</li></ol>
    +<p>1. foo 2. 3. bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '285'], returncode=1, stdout='Example 285 (lines 4698-4708) List i… (+207 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ae5a8f7b-bc96-51e3-beb8-1971f6000fbb.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7c2784ab-4131-5ff9-a6b7-5861d5c13cd1 (FEATURE-ListItems.md)
  intent: Example 286: a list may consist of a single empty item.
  return code: 1
  stdout:
    Example 286 (lines 4713-4719) List items
    *
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li></li></ul>
    +<p>*</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '286'], returncode=1, stdout='Example 286 (lines 4713-4719) List i… (+151 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7c2784ab-4131-5ff9-a6b7-5861d5c13cd1.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 2ee3a307-0566-51c7-8d59-fc285a62c6b5 (FEATURE-ListItems.md)
  intent: Example 293: indentation partially removed on a continuation line is still lazy continuation.
  return code: 1
  stdout:
    Example 293 (lines 4871-4879) List items
      1.  A paragraph
        with two lines.
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol><li>A paragraph with two lines.</li></ol>
    +<p>1. A paragraph with two lines.</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '293'], returncode=1, stdout='Example 293 (lines 4871-4879) List i… (+244 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "2ee3a307-0566-51c7-8d59-fc285a62c6b5.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9a8a41ff-adab-5dbf-90c2-ef90dec00dac (FEATURE-ListItems.md)
  intent: Example 294: lazy continuation through nested block quote, list, and block quote.
  return code: 1
  stdout:
    Example 294 (lines 4884-4898) List items
    > 1. > Blockquote
    continued here.
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<blockquote><ol><li><blockquote><p>Blockquote continued here.</p></blockquote></li></ol></blockquote>
    +<blockquote><p>1. &gt; Blockquote continued here.</p></blockquote>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '294'], returncode=1, stdout='Example 294 (lines 4884-4898) List i… (+325 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9a8a41ff-adab-5dbf-90c2-ef90dec00dac.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 0a1681e1-a0c5-5bb8-8b10-3614a0137584 (FEATURE-ListItems.md)
  intent: Example 295: the same nesting with the outer block quote marker repeated on the continuation line.
  return code: 1
  stdout:
    Example 295 (lines 4901-4915) List items
    > 1. > Blockquote
    > continued here.
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<blockquote><ol><li><blockquote><p>Blockquote continued here.</p></blockquote></li></ol></blockquote>
    +<blockquote><p>1. &gt; Blockquote continued here.</p></blockquote>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '295'], returncode=1, stdout='Example 295 (lines 4901-4915) List i… (+327 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0a1681e1-a0c5-5bb8-8b10-3614a0137584.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9d3a89b9-0ff2-5ece-892b-372753c95ea6 (FEATURE-ListItems.md)
  intent: Example 296: each sublist level needs two spaces of indentation.
  return code: 1
  stdout:
    Example 296 (lines 4929-4950) List items
    - foo
      - bar
        - baz
          - boo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo<ul><li>bar<ul><li>baz<ul><li>boo</li></ul></li></ul></li></ul></li></ul>
    +<p>- foo - bar - baz - boo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '296'], returncode=1, stdout='Example 296 (lines 4929-4950) List i… (+276 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9d3a89b9-0ff2-5ece-892b-372753c95ea6.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: e04ba5fc-990a-5ae2-a8c2-2f51ee2a2bde (FEATURE-ListItems.md)
  intent: Example 297: one space of extra indentation is not enough for a sublist, so all items are siblings.
  return code: 1
  stdout:
    Example 297 (lines 4955-4967) List items
    - foo
     - bar
      - baz
       - boo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li>foo</li><li>bar</li><li>baz</li><li>boo</li></ul>
    +<p>- foo - bar - baz - boo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '297'], returncode=1, stdout='Example 297 (lines 4955-4967) List i… (+243 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "e04ba5fc-990a-5ae2-a8c2-2f51ee2a2bde.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: f5d03424-1535-5b26-acce-5c7a0f046fe8 (FEATURE-ListItems.md)
  intent: Example 298: a wider ordered marker needs four spaces for a sublist.
  return code: 1
  stdout:
    Example 298 (lines 4972-4983) List items
    10) foo
        - bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol start="10"><li>foo<ul><li>bar</li></ul></li></ol>
    +<p>10) foo - bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '298'], returncode=1, stdout='Example 298 (lines 4972-4983) List i… (+215 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f5d03424-1535-5b26-acce-5c7a0f046fe8.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: eecd360a-d022-5a69-a77d-095886834022 (FEATURE-ListItems.md)
  intent: Example 299: three spaces is not enough, so the bullet starts a separate list after an ordered list.
  return code: 1
  stdout:
    Example 299 (lines 4988-4998) List items
    10) foo
       - bar
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol start="10"><li>foo</li></ol><ul><li>bar</li></ul>
    +<p>10) foo - bar</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '299'], returncode=1, stdout='Example 299 (lines 4988-4998) List i… (+214 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "eecd360a-d022-5a69-a77d-095886834022.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c4406eb4-5d3d-5798-9e2d-0083e5b3a5c3 (FEATURE-ListItems.md)
  intent: Example 300: a list may be the first block of a list item.
  return code: 1
  stdout:
    Example 300 (lines 5003-5013) List items
    - - foo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ul><li><ul><li>foo</li></ul></li></ul>
    +<p>- - foo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '300'], returncode=1, stdout='Example 300 (lines 5003-5013) List i… (+184 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c4406eb4-5d3d-5798-9e2d-0083e5b3a5c3.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4e616822-0d4a-5ce1-9747-8807d8ff827e (FEATURE-ListItems.md)
  intent: Example 301: three markers on one line nest ordered, bullet, and ordered lists with start 2.
  return code: 1
  stdout:
    Example 301 (lines 5016-5030) List items
    1. - 2. foo
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<ol><li><ul><li><ol start="2"><li>foo</li></ol></li></ul></li></ol>
    +<p>1. - 2. foo</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['python3', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/commonmark', '--spec', 'sources/spec.txt', '--pattern', '^List items$', '--number', '301'], returncode=1, stdout='Example 301 (lines 5016-5030) List i… (+220 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4e616822-0d4a-5ce1-9747-8807d8ff827e.py", line 7, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 45cbef4c-2255-56ff-ab1f-6dd24b70b280 (FEATURE-ListItems.md)
  intent: Example 257: a paragraph indented one space under a bullet is outside the item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 064cf7fb-7f6e-5be0-a01d-40dba637fbe5 (FEATURE-ListItems.md)
  intent: Example 259: content indented five columns after a wide-gap marker is an indented code block.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4d3249f3-aa62-5887-9f94-d26da3a2d6ba (FEATURE-ListItems.md)
  intent: Example 262: a paragraph not indented past the block quote marker is outside the list item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 90b734f9-12f5-56b5-a17a-24628346c4d6 (FEATURE-ListItems.md)
  intent: Example 267: a nine-digit start number is accepted and rendered as the start attribute.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 37d112fd-fdd1-5d3c-b111-4562ddd221d8 (FEATURE-ListItems.md)
  intent: Example 269: start number 0 is a valid ordered list start.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: a8c4babd-1ff9-589c-9269-eafff0cc8391 (FEATURE-ListItems.md)
  intent: Example 270: leading zeros in the start number are dropped in the start attribute.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b10813bc-58ef-51b7-aef6-a281a8f03a3f (FEATURE-ListItems.md)
  intent: Example 278: a less-indented paragraph after a wide-gap item ends the item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2584c02d-36af-5235-a97e-f205da3ae549 (FEATURE-ListItems.md)
  intent: Example 280: items starting with a blank line take their content from the following indented lines.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b2b25353-dc11-53bd-8a28-1d28795a9284 (FEATURE-ListItems.md)
  intent: Example 281: spaces after a marker on a blank-start item do not change the required indentation.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7c6f4305-1514-5cdc-a802-0dc972ec8a12 (FEATURE-ListItems.md)
  intent: Example 282: an item may begin with at most one blank line.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 5ca2acff-b222-5651-b7e5-5df6b6e5aa9b (FEATURE-ListItems.md)
  intent: Example 283: an empty bullet item between two items renders an empty li.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 00935c94-14e8-5977-8f2b-e51399445054 (FEATURE-ListItems.md)
  intent: Example 284: spaces after the marker of an empty item do not matter.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ae5a8f7b-bc96-51e3-beb8-1971f6000fbb (FEATURE-ListItems.md)
  intent: Example 285: an empty ordered list item between two items.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 7c2784ab-4131-5ff9-a6b7-5861d5c13cd1 (FEATURE-ListItems.md)
  intent: Example 286: a list may consist of a single empty item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 2ee3a307-0566-51c7-8d59-fc285a62c6b5 (FEATURE-ListItems.md)
  intent: Example 293: indentation partially removed on a continuation line is still lazy continuation.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9a8a41ff-adab-5dbf-90c2-ef90dec00dac (FEATURE-ListItems.md)
  intent: Example 294: lazy continuation through nested block quote, list, and block quote.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 0a1681e1-a0c5-5bb8-8b10-3614a0137584 (FEATURE-ListItems.md)
  intent: Example 295: the same nesting with the outer block quote marker repeated on the continuation line.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 9d3a89b9-0ff2-5ece-892b-372753c95ea6 (FEATURE-ListItems.md)
  intent: Example 296: each sublist level needs two spaces of indentation.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: e04ba5fc-990a-5ae2-a8c2-2f51ee2a2bde (FEATURE-ListItems.md)
  intent: Example 297: one space of extra indentation is not enough for a sublist, so all items are siblings.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: f5d03424-1535-5b26-acce-5c7a0f046fe8 (FEATURE-ListItems.md)
  intent: Example 298: a wider ordered marker needs four spaces for a sublist.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: eecd360a-d022-5a69-a77d-095886834022 (FEATURE-ListItems.md)
  intent: Example 299: three spaces is not enough, so the bullet starts a separate list after an ordered list.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: c4406eb4-5d3d-5798-9e2d-0083e5b3a5c3 (FEATURE-ListItems.md)
  intent: Example 300: a list may be the first block of a list item.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4e616822-0d4a-5ce1-9747-8807d8ff827e (FEATURE-ListItems.md)
  intent: Example 301: three markers on one line nest ordered, bullet, and ordered lists with start 2.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
I'll start by inspecting the build directory and the current state of the application.The parser has block quotes, but no list containers yet. Before designing the change, I'll check the existing tests' conventions and whether any test depends on the internal `_quotes` stack.The `.venv` exists, so I'll use it for pytest. Next I'll get a baseline of the unit tests and the list-items conformance examples, plus the list of example numbers in that section.Baseline is green: 529 unit tests pass. The section has 48 examples (255–302). I'll print the ones I haven't read yet so I can see every case the parser has to handle.Baseline is clear. Key facts before I design the change:

- `parse_blocks` tracks open containers in a flat `_quotes` stack. Lists need a stack that also holds list and list-item containers, so I'm generalizing that.
- No test touches `_quotes`, so the refactor is contained.
- The pattern run shows 8 passing and 40 failing in this section. Those baseline numbers matter for the regression check.

I'll check how the normalizer treats whitespace, since that decides how tight `<li>` output must look.The normalizer collapses whitespace around block tags, so tight `<li>` output can follow the spec's compact form.

My plan, before I edit:

- **Containers:** replace the `_quotes` stack with `_stack`, holding block quotes, lists, and list items. A list is matched without consuming text, so a list stays in the stack while its items match.
- **Lists:** a list is kept across a new item of the same type. A blank line can close an item without closing its list (`-`, blank, blank, `  foo` must end the list, while `-` blank blank `- c` should keep it).
- **Items:** an item's content is re-parsed by the normal block-start path, so nested lists, quotes, headings, and code all work inside items.
- **Rendering:** lists render tight by default, so direct paragraphs of an item are emitted without `<p>`.

I'll rewrite `blocks.py` in full, keeping every existing helper byte-for-byte except where the container logic changes.I left two junk placeholder lines in the file (`_THEMATIC_BREAK_OPEN` and `_FENCE_OPEN_UNUSED`). They are unused, so I'll remove them.Next, rendering. Lists emit `<ul>`/`<ol>` with an optional `start`, and items emit `<li>`. Direct paragraphs of a tight list item drop their `<p>` wrapper, but paragraphs nested inside a quote keep it.Now I'll run the existing unit tests, then the declared scope for this block: the `List items` section only.Unit tests stay green at 529. Every declared acceptance example passes except **282**, which is an acceptance criterion. I'll look at its diff.The expected output shows `-` followed by one blank line ends the item. My rule let one blank through, so I had the count off by one. I'll check examples 280 and 281 before I change it, so the fix matches the whole group.The spec's rule is simpler than I wrote: an item that starts blank is empty, and the first blank line after its marker ends it. The "one blank line" allowance is the marker line itself. I'll simplify `_match_item` to match that and drop the unneeded counter.I'll update the `Block` docstring to match the two item attributes that remain.Next, I'll re-run the unit tests and the full section, then check that every failing example is one the spec gates out (loose-list detection or setext headings).All 23 declared acceptance examples now exit 0. The 17 remaining failures in the section are exactly the set the spec gates out: 256, 258, 260, 261, 264, 265, 266, 272, 273, 275, 276, 279, 288, 289, 290, 292 (loose-list detection, FEATURE-Lists.md) and 302 (setext headings). None of them is a failure of this block.

Next I'll write the project's unit tests. I'll probe the behaviours I plan to pin down, so each expected value is checked against the spec rather than just copied from output.Nearly all of these match the spec. Two things to fix:

1. **Formatting:** a tight item renders as `<li>a\n</li>`. The normalizer hides that, but the raw output should be `<li>a</li>`, so the newline should appear only between blocks.
2. **Known gap, not a bug here:** `- a` / two blanks / `  b` gives `a\nb` in one tight paragraph group. The spec wants two loose paragraphs, which is gated by FEATURE-Lists.md (example 264 is in the gated set).

I'll fix the newline placement in `render.py`.The paragraph branch still appends `\n` on its own, so I'll make it return bare text and let the item renderer place separators.Now I'll check whether the unit tests can compare the 23 declared examples strictly against the spec's own HTML. If the output matches byte-for-byte, the unit tests can prove each declared assertion directly, without relying on the normalizer.Seven of the 23 differ only by one newline after `<li>` when the item opens with a block element. That matches the spec's own layout, which puts a newline before any block that opens an item and keeps tight text inline. I'll adopt that layout so the output matches the spec byte-for-byte.All 23 declared examples now match the spec byte-for-byte, and the section total is unchanged at 31 of 48, with the same 17 gated failures. Unit tests are still green.

Next is the project test file. Its hand-written cases cover every behaviour the spec calls out. The 23 declared examples go in as well, using the spec's own HTML, so each declared assertion is also proven at the unit level. I'll generate that table from the spec so the strings aren't hand-copied.Two things to fix before running: the nested-list helper passes `keepends=True` strings into `parse_blocks`, which expects bare lines, and one test name reads badly.Now I'll fill the declared-examples table from the spec dump. The script rewrites only the placeholder inside the new test file and reads from `/tmp`, so nothing under `sources/` changes.The test file already contained the inserted table, so the message about it changing on disk is just my own scripted edit. It's expected, and I'm keeping it. The 94 list-item tests pass. Next I'll run the full unit suite, the scoped conformance run, and a check for leftover placeholders.The unit suite is at 623 passing (529 existing plus 94 new). All 23 declared examples exit 0. I'll confirm the 17 remaining failures are still the gated set after the final render change.The list-item block is implemented. All 23 declared acceptance examples pass, and the unit suite is green at 623 tests.

**Verification**
- `.venv/bin/python -m pytest -q`: 623 passed (529 existing, 94 new).
- Scoped conformance, `--pattern '^List items$'`: 31 passed, 17 failed. Each of the 23 declared examples exits 0 individually. I did not run `sources/full_test.sh` because this story is scoped.
- The 17 failures are exactly the spec's gated set: 256, 258, 260, 261, 264, 265, 266, 272, 273, 275, 276, 279, 288, 289, 290, 292 need loose-list detection (FEATURE-Lists.md), and 302 needs setext headings. They are expected to fail in this block.

**What changed**
- `commonmark_core/blocks.py`: the flat `_quotes` stack is now a container stack of block quotes, lists, and list items. Lists are matched without consuming text. A blank line can close an item without closing its list, so a following item of the same type continues it.
- `commonmark_core/render.py`: emits `<ul>`/`<ol>` (with `start` when not 1) and `<li>`. Lists render tight, so direct paragraphs of an item have no `<p>`. Output matches the spec byte-for-byte for all 23 declared examples.
- `tests/test_list_items.py`: 94 tests covering markers, start numbers, content offsets, blank-start items, thematic-break precedence, paragraph interruption, lazy continuation, nesting, block-tree attributes, and idempotence. The 23 declared examples are also checked against the spec's HTML.

**Choices I made**
- List items are handled by a dedicated path rather than the `_BLOCK_STARTS` hook tuple. A list item has to reuse the open list, which the generic interrupt would close.
- A list item whose marker line is blank ends at the first blank line that follows, per example 282.

<blueprint-decisions>
[{"spec":"FEATURE-ListItems.md","severity":"Low","subject":"List item start is not in the block-start hook tuple","decision":"Block starts are a hook tuple, but list items reuse an open list, which the generic interrupt would close. I handle them in a separate _start_list_item path, checked after the hook tuple so thematic breaks keep precedence. Is that acceptable, or should list items move into the hook tuple on replan?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/blocks.py
- commonmark_core/render.py
- tests/test_list_items.py

SUMMARY:
List items are implemented per FEATURE-ListItems.md. The block parser now tracks lists and list items on the same container stack as block quotes. Lists render tight by default. All 23 declared acceptance examples pass with exit 0 and match the spec HTML byte-for-byte. The unit suite passes (623 tests). The scoped list-items section has 31 of 48 passing; the 17 failures are the examples the spec gates to FEATURE-Lists.md (loose lists) and to setext headings (example 302). The full conformance suite was not run because this story is scoped.

BLOCKERS:
- None. The 17 gated failures are expected for this block; they belong to FEATURE-Lists.md and the setext integration story.
