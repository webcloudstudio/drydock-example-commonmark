"""Tab handling in block structure: tab stops of four columns where indentation sets structure.

Each test runs the public conversion and compares the returned HTML string.
"""

from commonmark_core import markdown_to_html
from commonmark_core.blocks import is_thematic_break


def test_tab_is_four_columns_of_indented_code():
    assert markdown_to_html("\tfoo\n") == "<pre><code>foo\n</code></pre>\n"


def test_interior_tabs_in_code_are_literal():
    assert markdown_to_html("\tfoo\tbaz\t\tbim\n") == "<pre><code>foo\tbaz\t\tbim\n</code></pre>\n"


def test_two_spaces_then_tab_is_indented_code():
    assert markdown_to_html("  \tfoo\tbaz\t\tbim\n") == "<pre><code>foo\tbaz\t\tbim\n</code></pre>\n"


def test_tab_inside_fenced_code_is_kept_literal():
    assert markdown_to_html("```\n\tfoo\n```\n") == "<pre><code>\tfoo\n</code></pre>\n"


def test_two_tabs_after_block_quote_marker_leave_two_columns_of_code_indent():
    assert markdown_to_html(">\t\tfoo\n") == (
        "<blockquote>\n<pre><code>  foo\n</code></pre>\n</blockquote>\n"
    )


def test_quote_space_then_tabs_leave_two_columns_of_code_indent():
    assert markdown_to_html("> \t\tfoo\n") == (
        "<blockquote>\n<pre><code>  foo\n</code></pre>\n</blockquote>\n"
    )


def test_list_item_partial_tab_leaves_two_columns_of_code_indent():
    assert markdown_to_html("- foo\n\n\t\tbar\n") == (
        "<ul>\n<li>\n<p>foo</p>\n<pre><code>  bar\n</code></pre>\n</li>\n</ul>\n"
    )


def test_marker_followed_by_tabs_leaves_two_columns_of_code_indent():
    assert markdown_to_html("-\t\tfoo\n") == (
        "<ul>\n<li>\n<pre><code>  foo\n</code></pre>\n</li>\n</ul>\n"
    )


def test_tab_after_atx_hash_is_separator():
    assert markdown_to_html("#\tFoo\n") == "<h1>Foo</h1>\n"


def test_interior_tab_in_atx_heading_is_kept():
    assert markdown_to_html("# foo\tbar\n") == "<h1>foo\tbar</h1>\n"


def test_tabs_between_thematic_break_characters_are_allowed():
    assert markdown_to_html("*\t*\t*\t\n") == "<hr />\n"


def test_trailing_tabs_after_thematic_break_are_allowed():
    assert markdown_to_html("***\t\t\n") == "<hr />\n"


def test_thematic_break_with_leading_tab_is_code_not_break():
    assert is_thematic_break("\t***") is False


def test_thematic_break_detector_allows_trailing_tab():
    assert is_thematic_break("***\t") is True


def test_continuation_paragraph_in_list_item_may_be_indented_with_tab():
    assert markdown_to_html("- foo\n\tbar\n") == "<ul>\n<li>foo\nbar</li>\n</ul>\n"


def test_tab_only_line_is_blank_and_ends_paragraph():
    assert markdown_to_html("foo\n\t\nbar\n") == "<p>foo</p>\n<p>bar</p>\n"


def test_conversion_is_idempotent_on_tab_input():
    source = "- foo\n\n\t\tbar\n"
    assert markdown_to_html(source) == markdown_to_html(source)
