"""Lists: tight and loose rendering, and the ``tight`` flag on the list block.

Each test acts on ``markdown_to_html`` or ``parse_blocks``, then reads the result back: the HTML
string, or the list block's ``tight`` attribute from the block tree.
"""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def top_level_lists(lines):
    """Return the top-level list blocks of ``lines``, in document order."""
    return [child for child in parse_blocks(lines).children if child.type == "list"]


def test_items_on_adjacent_lines_form_a_tight_list():
    assert markdown_to_html("- a\n- b\n") == "<ul>\n<li>a</li>\n<li>b</li>\n</ul>\n"


def test_tight_list_block_is_flagged_tight():
    assert top_level_lists(["- a", "- b"])[0].attrs["tight"] is True


def test_blank_line_between_items_makes_list_loose():
    assert markdown_to_html("- a\n\n- b\n") == (
        "<ul>\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n</li>\n</ul>\n"
    )


def test_loose_list_block_is_flagged_loose():
    assert top_level_lists(["- a", "", "- b"])[0].attrs["tight"] is False


@pytest.mark.parametrize("blank_lines", [2, 3, 5])
def test_any_number_of_blank_lines_between_items_makes_list_loose(blank_lines):
    markdown = "- a\n" + "\n" * blank_lines + "- b\n"
    assert markdown_to_html(markdown) == (
        "<ul>\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n</li>\n</ul>\n"
    )


def test_blank_line_between_two_paragraphs_of_one_item_makes_list_loose():
    assert markdown_to_html("- a\n\n  b\n") == "<ul>\n<li>\n<p>a</p>\n<p>b</p>\n</li>\n</ul>\n"


def test_trailing_blank_line_after_last_item_keeps_list_tight():
    assert markdown_to_html("- a\n- b\n\nc\n") == (
        "<ul>\n<li>a</li>\n<li>b</li>\n</ul>\n<p>c</p>\n"
    )


def test_blank_line_inside_fenced_code_does_not_loosen_list():
    assert markdown_to_html("- ```\n  a\n\n  b\n  ```\n- c\n") == (
        "<ul>\n<li>\n<pre><code>a\n\nb\n</code></pre>\n</li>\n<li>c</li>\n</ul>\n"
    )


def test_blank_line_inside_nested_item_loosens_only_the_innermost_list():
    assert markdown_to_html("- a\n  - b\n\n    c\n- d\n") == (
        "<ul>\n<li>a\n<ul>\n<li>\n<p>b</p>\n<p>c</p>\n</li>\n</ul>\n</li>\n<li>d</li>\n</ul>\n"
    )


def test_blank_line_between_sublist_items_loosens_only_the_sublist():
    assert markdown_to_html("- a\n  - b\n\n  - c\n- d\n") == (
        "<ul>\n<li>a\n<ul>\n<li>\n<p>b</p>\n</li>\n<li>\n<p>c</p>\n</li>\n</ul>\n</li>\n"
        "<li>d</li>\n</ul>\n"
    )


def test_blank_line_after_nested_sublist_loosens_outer_list_only():
    assert markdown_to_html("* foo\n  * bar\n\n  baz\n") == (
        "<ul>\n<li>\n<p>foo</p>\n<ul>\n<li>bar</li>\n</ul>\n<p>baz</p>\n</li>\n</ul>\n"
    )


def test_blank_line_inside_block_quote_in_item_does_not_loosen_list():
    assert markdown_to_html("* a\n  > b\n  >\n* c\n") == (
        "<ul>\n<li>a\n<blockquote>\n<p>b</p>\n</blockquote>\n</li>\n<li>c</li>\n</ul>\n"
    )


def test_definition_only_paragraph_then_blank_line_still_counts_for_looseness():
    assert markdown_to_html("- [a]: /u\n\n  b\n") == "<ul>\n<li>\n<p>b</p>\n</li>\n</ul>\n"


def test_every_item_of_a_loose_list_keeps_paragraph_tags():
    assert markdown_to_html("- a\n- b\n\n  c\n") == (
        "<ul>\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n<p>c</p>\n</li>\n</ul>\n"
    )


def test_tight_item_paragraph_runs_inline_with_item_tag():
    assert markdown_to_html("- a\n  b\n") == "<ul>\n<li>a\nb</li>\n</ul>\n"


def test_nested_list_under_tight_item_starts_on_new_line():
    assert markdown_to_html("- a\n  - b\n") == "<ul>\n<li>a\n<ul>\n<li>b</li>\n</ul>\n</li>\n</ul>\n"


def test_ordered_loose_list_keeps_start_number():
    assert markdown_to_html("3. a\n\n4. b\n") == (
        '<ol start="3">\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n</li>\n</ol>\n'
    )


def test_ordered_loose_list_with_start_one_omits_start_attribute():
    assert markdown_to_html("1. a\n\n2. b\n") == (
        "<ol>\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n</li>\n</ol>\n"
    )


def test_single_item_list_is_tight_without_trailing_blank_line():
    assert top_level_lists(["- a"])[0].attrs["tight"] is True


def test_single_item_followed_by_blank_line_stays_tight():
    assert top_level_lists(["- a", ""])[0].attrs["tight"] is True
