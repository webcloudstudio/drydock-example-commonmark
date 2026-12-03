"""Block quotes: markers, lazy continuation, blank-line separation, nesting and rendering.

Each test acts on ``markdown_to_html`` or ``parse_blocks``, then reads the result back: the HTML
string or the block tree (child types, parent links, open flags, ``raw_text``).
"""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import Document, parse_blocks


def quote_children(lines):
    """Return the children of the single top-level block quote."""
    children = parse_blocks(lines).children
    assert [child.type for child in children] == ["block_quote"]
    return children[0].children


@pytest.mark.parametrize(
    ("markdown", "expected"),
    [
        ("> foo\n", "<blockquote>\n<p>foo</p>\n</blockquote>\n"),
        (">\n", "<blockquote>\n</blockquote>\n"),
        (">\n>\n", "<blockquote>\n</blockquote>\n"),
        ("> # Foo\n", "<blockquote>\n<h1>Foo</h1>\n</blockquote>\n"),
        (">foo\n", "<blockquote>\n<p>foo</p>\n</blockquote>\n"),
        ("   > foo\n", "<blockquote>\n<p>foo</p>\n</blockquote>\n"),
        (">\tfoo\n", "<blockquote>\n<p>foo</p>\n</blockquote>\n"),
        (">     code\n", "<blockquote>\n<pre><code>code\n</code></pre>\n</blockquote>\n"),
    ],
)
def test_marker_forms_render_a_quote(markdown, expected):
    assert markdown_to_html(markdown) == expected


@pytest.mark.parametrize("markdown", ["    > foo\n", "\t> foo\n"])
def test_marker_indented_four_columns_is_code_not_quote(markdown):
    assert markdown_to_html(markdown) == "<pre><code>&gt; foo\n</code></pre>\n"


def test_consecutive_marked_lines_form_one_quote():
    assert quote_children(["> aaa", "> bbb"])[0].raw_text == "aaa\nbbb"
    assert len(quote_children(["> aaa", "> bbb"])) == 1


def test_bare_marker_line_separates_paragraphs_inside_one_quote():
    assert markdown_to_html("> aaa\n>\n> bbb\n") == (
        "<blockquote>\n<p>aaa</p>\n<p>bbb</p>\n</blockquote>\n"
    )


def test_blank_line_separates_two_quotes():
    assert markdown_to_html("> foo\n\n> bar\n") == (
        "<blockquote>\n<p>foo</p>\n</blockquote>\n<blockquote>\n<p>bar</p>\n</blockquote>\n"
    )


def test_blank_line_ends_quote_and_following_text_is_outside():
    assert markdown_to_html("> foo\n\nbar\n") == (
        "<blockquote>\n<p>foo</p>\n</blockquote>\n<p>bar</p>\n"
    )


def test_lazy_line_continues_paragraph_inside_quote():
    assert markdown_to_html("> foo\nbar\n") == "<blockquote>\n<p>foo\nbar</p>\n</blockquote>\n"


def test_lazy_line_may_be_over_indented():
    assert markdown_to_html("> foo\n    bar\n") == (
        "<blockquote>\n<p>foo\nbar</p>\n</blockquote>\n"
    )


def test_marked_and_lazy_lines_join_one_paragraph():
    assert markdown_to_html("> foo\nbar\n> baz\n") == (
        "<blockquote>\n<p>foo\nbar\nbaz</p>\n</blockquote>\n"
    )


def test_lazy_line_does_not_extend_indented_code():
    assert markdown_to_html(">     code\nbaz\n") == (
        "<blockquote>\n<pre><code>code\n</code></pre>\n</blockquote>\n<p>baz</p>\n"
    )


def test_lazy_line_does_not_extend_fenced_code_which_closes_with_quote():
    assert markdown_to_html("> ```\nfoo\n") == (
        "<blockquote>\n<pre><code></code></pre>\n</blockquote>\n<p>foo</p>\n"
    )


def test_fenced_code_inside_quote_keeps_marker_text_as_content():
    assert markdown_to_html("> ```\n> > foo\n> ```\n") == (
        "<blockquote>\n<pre><code>&gt; foo\n</code></pre>\n</blockquote>\n"
    )


def test_thematic_break_is_not_lazy_and_ends_quote():
    assert markdown_to_html("> foo\n***\n") == (
        "<blockquote>\n<p>foo</p>\n</blockquote>\n<hr />\n"
    )


def test_quote_interrupts_paragraph():
    assert markdown_to_html("foo\n> bar\n") == "<p>foo</p>\n<blockquote>\n<p>bar</p>\n</blockquote>\n"


def test_empty_quote_followed_by_text_renders_both():
    assert markdown_to_html(">\nfoo\n") == "<blockquote>\n</blockquote>\n<p>foo</p>\n"


def test_quote_with_only_reference_definition_has_no_paragraph():
    document = parse_blocks(["> [foo]: /url"])
    quote = document.children[0]
    assert quote.type == "block_quote"
    assert quote.children == []
    assert document.refmap["foo"] == ("/url", "")
    assert markdown_to_html("> [foo]: /url\n") == "<blockquote>\n</blockquote>\n"


def test_nested_quote_renders_inside_outer_quote():
    assert markdown_to_html("> > foo\n") == (
        "<blockquote>\n<blockquote>\n<p>foo</p>\n</blockquote>\n</blockquote>\n"
    )


def test_nested_quote_may_omit_inner_markers_lazily():
    assert markdown_to_html("> > foo\n> bar\n") == (
        "<blockquote>\n<blockquote>\n<p>foo\nbar</p>\n</blockquote>\n</blockquote>\n"
    )


def test_nested_quote_joins_mixed_depth_lines_into_one_paragraph():
    assert markdown_to_html("> > a\n> b\n> > c\n") == (
        "<blockquote>\n<blockquote>\n<p>a\nb\nc</p>\n</blockquote>\n</blockquote>\n"
    )


def test_nested_quote_closes_when_outer_quote_ends():
    assert markdown_to_html("> > a\n\nb\n") == (
        "<blockquote>\n<blockquote>\n<p>a</p>\n</blockquote>\n</blockquote>\n<p>b</p>\n"
    )


def test_quote_block_is_closed_with_document_parent():
    document = parse_blocks(["> foo"])
    quote = document.children[0]
    assert isinstance(document, Document)
    assert quote.parent is document
    assert quote.is_open is False
    assert quote.children[0].parent is quote


def test_quote_children_are_paragraph_blocks_with_raw_text():
    children = quote_children(["> aaa", "bbb"])
    assert [child.type for child in children] == ["paragraph"]
    assert children[0].raw_text == "aaa\nbbb"


def test_quote_with_nested_quote_has_block_quote_child():
    children = quote_children(["> > aaa"])
    assert [child.type for child in children] == ["block_quote"]


def test_quote_without_content_has_no_children():
    assert quote_children([">"]) == []


def test_parsing_same_quote_twice_gives_same_html():
    text = "> foo\nbar\n\n> baz\n"
    assert markdown_to_html(text) == markdown_to_html(text)
