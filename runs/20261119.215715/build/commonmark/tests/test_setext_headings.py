"""Setext headings: a paragraph underlined with ``=`` (level 1) or ``-`` (level 2).

Each test acts on ``markdown_to_html`` or ``parse_blocks``, then reads the result back: the HTML
string, the block tree (type, level, content) or the document's link reference map.
"""

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def test_equals_underline_makes_level_one_heading():
    assert markdown_to_html("Foo\n===\n") == "<h1>Foo</h1>\n"


def test_dash_underline_makes_level_two_heading():
    assert markdown_to_html("Foo\n---\n") == "<h2>Foo</h2>\n"


def test_setext_heading_block_carries_level_and_content():
    heading = parse_blocks(["Foo", "==="]).children[0]
    assert (heading.type, heading.attrs["level"], heading.raw_text) == ("heading", 1, "Foo")


def test_underline_of_any_length_makes_heading():
    assert markdown_to_html("Foo\n-------------------------\n") == "<h2>Foo</h2>\n"


def test_multi_line_paragraph_becomes_one_heading():
    assert markdown_to_html("Foo\nBar\n---\n") == "<h2>Foo\nBar</h2>\n"


def test_heading_content_has_leading_and_trailing_whitespace_removed():
    assert markdown_to_html("   Foo\n   bar   \n===\n") == "<h1>Foo\nbar</h1>\n"


def test_underline_indented_up_to_three_spaces_makes_heading():
    assert markdown_to_html("Foo\n   ===\n") == "<h1>Foo</h1>\n"


def test_trailing_spaces_and_tabs_after_underline_are_allowed():
    assert markdown_to_html("Foo\n===   \t\n") == "<h1>Foo</h1>\n"


def test_underline_indented_four_spaces_is_paragraph_text():
    assert markdown_to_html("Foo\n    ---\n") == "<p>Foo\n---</p>\n"


def test_underline_with_internal_space_is_paragraph_text():
    assert markdown_to_html("Foo\n= =\n") == "<p>Foo\n= =</p>\n"


def test_dash_run_with_internal_space_is_a_thematic_break_not_an_underline():
    assert markdown_to_html("Foo\n--- -\n") == "<p>Foo</p>\n<hr />\n"


def test_equals_line_without_preceding_paragraph_is_paragraph_text():
    assert markdown_to_html("===\n") == "<p>===</p>\n"


def test_equals_line_after_blank_line_is_paragraph_text():
    assert markdown_to_html("Foo\n\n===\n") == "<p>Foo</p>\n<p>===</p>\n"


def test_heading_followed_by_paragraph():
    assert markdown_to_html("Foo\n===\nbar\n") == "<h1>Foo</h1>\n<p>bar</p>\n"


def test_atx_line_after_paragraph_is_not_an_underline():
    assert markdown_to_html("Foo\n# bar\n") == "<p>Foo</p>\n<h1>bar</h1>\n"


def test_dash_line_after_thematic_break_is_a_thematic_break():
    assert markdown_to_html("***\nfoo\n---\n") == "<hr />\n<h2>foo</h2>\n"


def test_dash_line_after_list_item_is_a_thematic_break():
    assert markdown_to_html("- Foo\n---\n") == "<ul>\n<li>Foo</li>\n</ul>\n<hr />\n"


def test_underline_inside_list_item_makes_heading_in_item():
    assert markdown_to_html("- Foo\n  ---\n") == "<ul>\n<li>\n<h2>Foo</h2>\n</li>\n</ul>\n"


def test_dash_line_after_block_quote_is_a_thematic_break_outside_the_quote():
    assert markdown_to_html("> Foo\n---\n") == (
        "<blockquote>\n<p>Foo</p>\n</blockquote>\n<hr />\n"
    )


def test_underline_inside_block_quote_makes_heading_in_quote():
    assert markdown_to_html("> Foo\n> ---\n") == "<blockquote>\n<h2>Foo</h2>\n</blockquote>\n"


def test_equals_line_is_not_a_lazy_underline_for_a_quoted_paragraph():
    assert markdown_to_html("> foo\nbar\n===\n") == (
        "<blockquote>\n<p>foo\nbar\n===</p>\n</blockquote>\n"
    )


def test_definition_before_text_is_extracted_and_heading_keeps_text():
    markdown = "[foo]: /url\nBar\n===\n"
    assert markdown_to_html(markdown) == "<h1>Bar</h1>\n"
    assert parse_blocks(markdown.splitlines()).refmap == {"foo": ("/url", "")}


def test_definition_only_paragraph_is_not_a_setext_heading():
    assert markdown_to_html("[foo]: /url\n===\n") == "<p>===</p>\n"


def test_definition_only_paragraph_then_dash_line_is_a_thematic_break():
    assert markdown_to_html("[foo]: /url\n---\n") == "<hr />\n"


def test_definition_only_paragraph_then_dash_line_still_records_the_definition():
    markdown = "[foo]: /url\n---\n"
    assert parse_blocks(markdown.splitlines()).refmap == {"foo": ("/url", "")}


def test_setext_heading_block_replaces_paragraph_without_a_second_block():
    children = parse_blocks(["Foo", "==="]).children
    assert [child.type for child in children] == ["heading"]
