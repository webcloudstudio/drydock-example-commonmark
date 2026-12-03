# Evidence: Block 14 · Service (block-14)

- block type: block
- date: 2026-11-19
- resulting state: closed/verified
- story points (combined assembled cost): 7574
- execution id: 20261119.232530.424Z-7d928c5e

## Stories built
- Images. (inl-008) [story]

## Stacked context
- stack: python_compact.md (SP 1245)
- compass: COMPASS.md (SP 905)
- implements: FEATURE-Images.md (SP 3005)
- context: ARCHITECTURE_compact.md (SP 599)
- stack: common_compact.md (SP 1653)

## Build directory changes
- commonmark_core/inlines.py
- tests/test_images.py

## Pre-build acceptance observation
- RED: d9d78d9a-67b5-5048-a9a3-de5f200da9cd (FEATURE-Images.md)
  intent: An inline image with a title renders as an img element with src, alt and title.
  return code: 1
  stdout:
    Example 574 (lines 8566-8570) Images
    ![foo](/url "title")
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo" src="/url" title="title"></p>
    +<p>!<a href="/url" title="title">foo</a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+413 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d9d78d9a-67b5-5048-a9a3-de5f200da9cd.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4dd52ec2-f6eb-57f9-94d5-ff1792f4bb0a (FEATURE-Images.md)
  intent: A shortcut image takes its alt from the plain text of a description that contains emphasis, and its title from the definition.
  return code: 1
  stdout:
    Example 575 (lines 8573-8579) Images
    ![foo *bar*]
    
    [foo *bar*]: train.jpg "train & tracks"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo bar" src="train.jpg" title="train &amp; tracks"></p>
    +<p>!<a href="train.jpg" title="train &amp; tracks">foo <em>bar</em></a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+501 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4dd52ec2-f6eb-57f9-94d5-ff1792f4bb0a.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ec04ec85-dc2f-54cf-b9db-4faedcbecd76 (FEATURE-Images.md)
  intent: A nested image inside an image description contributes only its text to the outer alt.
  return code: 1
  stdout:
    Example 576 (lines 8582-8586) Images
    ![foo ![bar](/url)](/url2)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo bar" src="/url2"></p>
    +<p>![foo !<a href="/url">bar</a>](/url2)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+410 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ec04ec85-dc2f-54cf-b9db-4faedcbecd76.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: d3f58d20-0a24-5dc7-ad5a-2c4f1200c621 (FEATURE-Images.md)
  intent: A link inside an image description is flattened to its text in the alt attribute.
  return code: 1
  stdout:
    Example 577 (lines 8589-8593) Images
    ![foo [bar](/url)](/url2)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo bar" src="/url2"></p>
    +<p>![foo <a href="/url">bar</a>](/url2)</p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+408 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d3f58d20-0a24-5dc7-ad5a-2c4f1200c621.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b3e43ffb-39a4-55e1-b204-7de086eee2c5 (FEATURE-Images.md)
  intent: A collapsed reference image resolves from its own description text.
  return code: 1
  stdout:
    Example 578 (lines 8603-8609) Images
    ![foo *bar*][]
    
    [foo *bar*]: train.jpg "train & tracks"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo bar" src="train.jpg" title="train &amp; tracks"></p>
    +<p>!<a href="train.jpg" title="train &amp; tracks">foo <em>bar</em></a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+503 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b3e43ffb-39a4-55e1-b204-7de086eee2c5.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: fa3319a2-039e-5329-afc8-367e57c2c946 (FEATURE-Images.md)
  intent: A plain inline image without a title omits the title attribute.
  return code: 1
  stdout:
    Example 580 (lines 8621-8625) Images
    ![foo](train.jpg)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo" src="train.jpg"></p>
    +<p>!<a href="train.jpg">foo</a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+392 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "fa3319a2-039e-5329-afc8-367e57c2c946.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ff98bb75-dc3e-5bc7-a25d-2fb028338e0d (FEATURE-Images.md)
  intent: An image with an empty description produces an empty alt attribute.
  return code: 1
  stdout:
    Example 583 (lines 8642-8646) Images
    ![](/url)
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="" src="/url"></p>
    +<p>!<a href="/url"></a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+368 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ff98bb75-dc3e-5bc7-a25d-2fb028338e0d.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4001d0b1-d357-5e81-85a0-0c059aa15e44 (FEATURE-Images.md)
  intent: A collapsed reference image with a title renders the definition's source and title.
  return code: 1
  stdout:
    Example 586 (lines 8671-8677) Images
    ![foo][]
    
    [foo]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo" src="/url" title="title"></p>
    +<p>!<a href="/url" title="title">foo</a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+424 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4001d0b1-d357-5e81-85a0-0c059aa15e44.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 68f6f651-9854-5ca4-abd5-c0e571a07631 (FEATURE-Images.md)
  intent: A shortcut reference image resolves from a bare bracketed description.
  return code: 1
  stdout:
    Example 590 (lines 8716-8722) Images
    ![foo]
    
    [foo]: /url "title"
    
    --- expected HTML
    +++ actual HTML
    @@ -1 +1 @@
    -<p><img alt="foo" src="/url" title="title"></p>
    +<p>!<a href="/url" title="title">foo</a></p>
    
    0 passed, 1 failed, 0 errored, 654 skipped
  stderr:
    --- drydock: progress ---
    cases: pass=0 fail=1 error=0 skip=654 total=655 from=result.stdout
    --- drydock: end progress ---
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python', 'sources/spec_tests.py', '--program', '/home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e… (+422 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "68f6f651-9854-5ca4-abd5-c0e571a07631.py", line 11, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 37b56381-5d7c-53e0-9f28-50608e577c3b (FEATURE-Images.md)
  intent: An escaped exclamation mark leaves a literal bang in front of an ordinary reference link.
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Post-build programmatic acceptance
- PASS: d9d78d9a-67b5-5048-a9a3-de5f200da9cd (FEATURE-Images.md)
  intent: An inline image with a title renders as an img element with src, alt and title.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4dd52ec2-f6eb-57f9-94d5-ff1792f4bb0a (FEATURE-Images.md)
  intent: A shortcut image takes its alt from the plain text of a description that contains emphasis, and its title from the definition.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ec04ec85-dc2f-54cf-b9db-4faedcbecd76 (FEATURE-Images.md)
  intent: A nested image inside an image description contributes only its text to the outer alt.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: d3f58d20-0a24-5dc7-ad5a-2c4f1200c621 (FEATURE-Images.md)
  intent: A link inside an image description is flattened to its text in the alt attribute.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: b3e43ffb-39a4-55e1-b204-7de086eee2c5 (FEATURE-Images.md)
  intent: A collapsed reference image resolves from its own description text.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: fa3319a2-039e-5329-afc8-367e57c2c946 (FEATURE-Images.md)
  intent: A plain inline image without a title omits the title attribute.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: ff98bb75-dc3e-5bc7-a25d-2fb028338e0d (FEATURE-Images.md)
  intent: An image with an empty description produces an empty alt attribute.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 4001d0b1-d357-5e81-85a0-0c059aa15e44 (FEATURE-Images.md)
  intent: A collapsed reference image with a title renders the definition's source and title.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 68f6f651-9854-5ca4-abd5-c0e571a07631 (FEATURE-Images.md)
  intent: A shortcut reference image resolves from a bare bracketed description.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped
- PASS: 37b56381-5d7c-53e0-9f28-50608e577c3b (FEATURE-Images.md)
  intent: An escaped exclamation mark leaves a literal bang in front of an ordinary reference link.
  target interpreter: /home/barlo/projects/drydock/uat/CommonMark/runs/20261119.215715/build/.drydock-candidates/924c1fd4-fcce-4819-9836-2e375d50876d/1c516e56-630e-4381-89fc-80b7e58f1ff4/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    1 passed, 0 failed, 0 errored, 654 skipped

## Build summary
Baseline is green (1075 unit tests), and the Images spec section fails 19 of 22 examples as expected. Now I'll add the image opener, the image node, and its rendering to `inlines.py`.Next, register the `!` trigger and add the image rendering branch.Now I'll run the Images spec section and the existing unit suite.All 22 Images examples pass and the 1075 unit tests stay green. Next I'll check the Links examples the story cites (519, 522, 533) and the sections most likely to regress.Every related section passes. Now I'll add a test module beside the existing ones, covering the image forms, escaping, alt flattening, and the delimiter-stack edge cases.I left a weak assertion (`or True`) and a redundant test in that file. Fixing both before running it.One failure, and it's my expectation, not the code: the text is `a `, then `x`, so `alt="a x"` is correct. Correcting the test.Images are implemented. All 22 `Images` spec examples pass, and the unit suite is at 1114 passing (1075 before, plus 39 new image tests).

**What changed**
- `commonmark_core/inlines.py`:
  - A `!` directly before `[` pushes an image opener on the delimiter stack. Any other `!` stays literal.
  - The existing look-for-link procedure now builds an `image` node for image openers. Inline, full, collapsed and shortcut forms all go through it.
  - Images don't deactivate earlier `[` openers, so a link can contain an image and an image can contain a link.
  - `alt` is computed as plain text: emphasis and link markup are dropped, nested image alt is flattened in, code span content is kept.
  - Rendering is `<img src alt title />`, with `src`, `alt` and `title` HTML-escaped and `title` omitted when empty or absent.
- `tests/test_images.py`: new tests for each form, alt flattening, escaping, bang literals, and bracket interactions. They check return values and parsed node attributes.

**Checks run**
- `sources/spec_tests.py --pattern '^Images$'`: 22 passed, 0 failed. This covers the numbered examples in the AC list (574–595).
- Links (90 passed, including 519, 522, 533), Backslash escapes, Emphasis, Code spans, Autolinks and Raw HTML sections: all pass, so no regressions there.
- `.venv/bin/python -m pytest -q`: 1114 passed.
- I did not run `sources/full_test.sh`, since this story is scoped. No `sources/` files were modified.

**Choices I made**
- Raw HTML inside an image description is dropped from `alt`, per the story's "plain-string content only" guardrail.
- Softbreaks and hard breaks inside a description become `\n` in `alt`. The spec doesn't pin this down.

<blueprint-decisions>
[{"spec":"FEATURE-Images.md","severity":"Low","subject":"Line endings inside image alt text","decision":"Softbreak and hard break nodes in an image description are rendered as a newline in alt. The spec does not say how line endings appear in alt. I chose newline to match the plain-text rendering used by the reference implementations. Is that acceptable?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- commonmark_core/inlines.py
- tests/test_images.py

SUMMARY:
Implemented image syntax (inline, full, collapsed and shortcut forms) by adding a `!` opener on the delimiter stack, building `image` nodes through the existing look-for-link procedure, computing plain-text alt, and rendering `<img src alt title />` with HTML escaping. Verified with the Images spec section (22/22), related Links and inline sections (all passing), and the unit suite (1114 passed). Full conformance suite was not run because the story is scoped.
