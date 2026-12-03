"""Indented code blocks: block tree, literal content and ``<pre><code>`` rendering."""

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def code_texts(lines):
    return [child.raw_text for child in parse_blocks(lines).children if child.type == "code_block"]


def test_four_spaces_render_pre_code():
    assert markdown_to_html("    foo\n") == "<pre><code>foo\n</code></pre>\n"


def test_block_is_closed_and_has_no_info_string():
    block = parse_blocks(["    foo"]).children[0]
    assert block.is_open is False
    assert block.attrs["fenced"] is False
    assert block.attrs["language"] is None


def test_content_is_html_escaped():
    assert markdown_to_html('    <a href="x">&\n') == (
        "<pre><code>&lt;a href=&quot;x&quot;&gt;&amp;\n</code></pre>\n"
    )


def test_content_is_not_parsed_as_markdown():
    assert markdown_to_html("    *not emphasis*\n") == (
        "<pre><code>*not emphasis*\n</code></pre>\n"
    )


def test_extra_indentation_beyond_four_columns_is_kept():
    assert markdown_to_html("      foo\n") == "<pre><code>  foo\n</code></pre>\n"


def test_tab_counts_as_four_columns():
    assert markdown_to_html("\tfoo\tbaz\t\tbim\n") == (
        "<pre><code>foo\tbaz\t\tbim\n</code></pre>\n"
    )


def test_trailing_spaces_are_kept_in_content():
    assert code_texts(["    foo  "]) == ["foo  \n"]


def test_chunks_separated_by_blank_lines_merge_into_one_block():
    assert code_texts(["    foo", "", "    bar"]) == ["foo\n\nbar\n"]


def test_interior_blank_line_keeps_extra_indentation():
    assert code_texts(["    foo", "      ", "    bar"]) == ["foo\n  \nbar\n"]


def test_leading_and_trailing_blank_lines_are_excluded():
    assert code_texts(["", "    foo", "", ""]) == ["foo\n"]


def test_indented_line_cannot_interrupt_paragraph():
    assert markdown_to_html("foo\n    bar\n") == "<p>foo\nbar</p>\n"


def test_paragraph_may_follow_code_without_blank_line():
    assert markdown_to_html("    foo\nbar\n") == "<pre><code>foo\n</code></pre>\n<p>bar</p>\n"


def test_three_spaces_is_not_code():
    assert markdown_to_html("   foo\n") == "<p>foo</p>\n"


def test_blank_line_only_gives_no_block():
    assert code_texts(["        "]) == []


def test_repeated_parse_gives_same_content():
    lines = ["    foo", "", "    bar"]
    assert code_texts(lines) == code_texts(lines)
