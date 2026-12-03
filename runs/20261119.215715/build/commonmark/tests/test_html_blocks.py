"""HTML blocks: the seven start and end condition kinds, raw output and interruption rules."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def html_blocks(lines):
    return [child for child in parse_blocks(lines).children if child.type == "html_block"]


def kinds(lines):
    return [child.type for child in parse_blocks(lines).children]


# Kind 1: <pre>, <script>, <style>, <textarea>; ends at the matching closing tag.
@pytest.mark.parametrize("tag", ["pre", "script", "style", "textarea", "PRE"])
def test_kind1_start_tags_are_html_blocks(tag):
    assert kinds([f"<{tag}>", "x"]) == ["html_block"]


def test_kind1_block_may_contain_blank_lines_until_end_tag():
    assert markdown_to_html("<pre>\n\nx\n</pre>\nafter\n") == "<pre>\n\nx\n</pre>\n<p>after</p>\n"


def test_kind1_end_tag_on_same_line_closes_immediately():
    assert markdown_to_html("<script>a</script>\nb\n") == "<script>a</script>\n<p>b</p>\n"


def test_kind1_end_tag_need_not_match_start_tag():
    assert markdown_to_html("<style>\na\n</pre>\n\nb\n") == "<style>\na\n</pre>\n<p>b</p>\n"


def test_kind1_without_end_runs_to_document_end():
    assert markdown_to_html("<style>\na\n\nb\n") == "<style>\na\n\nb\n"


def test_kind1_requires_separator_after_tag_name():
    # "<prefix>" is not kind 1, so it is a kind 7 block that ends at the blank line.
    assert markdown_to_html("<prefix>\n\nx\n") == "<prefix>\n<p>x</p>\n"


# Kind 2: comments; ends at -->.
def test_kind2_comment_may_span_blank_lines():
    assert markdown_to_html("<!-- a\n\nb -->\nc\n") == "<!-- a\n\nb -->\n<p>c</p>\n"


def test_kind2_comment_on_one_line_is_single_line_block():
    assert markdown_to_html("<!-- foo -->\nbar\n") == "<!-- foo -->\n<p>bar</p>\n"


# Kind 3: processing instructions; ends at ?>.
def test_kind3_processing_instruction_ends_at_terminator():
    assert markdown_to_html("<?php\n\necho 1;\n?>\nx\n") == "<?php\n\necho 1;\n?>\n<p>x</p>\n"


# Kind 4: declarations; ends at >.
def test_kind4_declaration_is_one_line_block():
    assert markdown_to_html("<!DOCTYPE html>\nx\n") == "<!DOCTYPE html>\n<p>x</p>\n"


def test_kind4_needs_letter_after_bang():
    assert kinds(["<! foo>"]) == ["paragraph"]


# Kind 5: CDATA; ends at ]]>.
def test_kind5_cdata_may_span_blank_lines_until_terminator():
    assert markdown_to_html("<![CDATA[\na\n\nb ]]>\nc\n") == (
        "<![CDATA[\na\n\nb ]]>\n<p>c</p>\n"
    )


def test_kind5_is_not_treated_as_kind4():
    assert markdown_to_html("<![CDATA[x]]>\n") == "<![CDATA[x]]>\n"


# Kind 6: block-level tag names; ends at a blank line.
@pytest.mark.parametrize("tag", ["div", "table", "h1", "/div", "DIV", "p", "section"])
def test_kind6_block_level_tags_start_blocks(tag):
    assert kinds([f"<{tag}>", "x"]) == ["html_block"]


def test_kind6_block_ends_at_blank_line_which_is_not_included():
    assert markdown_to_html("<div>\nfoo\n\nbar\n") == "<div>\nfoo\n<p>bar</p>\n"


def test_kind6_tag_may_be_followed_by_self_closing_marker():
    assert kinds(["<hr/>", "x"]) == ["html_block"]


def test_kind6_tag_name_must_end_at_separator():
    # "<divx>" is not kind 6, and as a kind 7 tag it cannot interrupt a paragraph.
    assert kinds(["foo", "<divx>"]) == ["paragraph"]


def test_kind6_non_block_tag_cannot_interrupt_paragraph():
    # "<span>" is only a kind 7 start, which cannot interrupt a paragraph.
    assert kinds(["foo", "<span>"]) == ["paragraph"]


def test_kind6_can_interrupt_paragraph():
    assert markdown_to_html("foo\n<div>\nbar\n") == "<p>foo</p>\n<div>\nbar\n"


# Kind 7: complete open or closing tag alone on its line; ends at a blank line.
def test_kind7_open_tag_alone_starts_block():
    assert markdown_to_html('<a href="x">\nfoo\n') == '<a href="x">\nfoo\n'


def test_kind7_closing_tag_alone_starts_block():
    assert markdown_to_html("</a>\nfoo\n") == "</a>\nfoo\n"


def test_kind7_any_tag_name_may_start_block():
    assert kinds(["<Warning>", "x"]) == ["html_block"]


def test_kind7_attributes_with_quoted_and_bare_values():
    assert kinds(["<a b=c d='e' f=\"g\">", "x"]) == ["html_block"]


def test_kind7_trailing_text_on_line_is_not_a_tag_block():
    assert kinds(['<a href="x"> foo', "x"]) == ["paragraph"]


def test_kind7_cannot_interrupt_paragraph():
    assert kinds(["foo", '<a href="x">']) == ["paragraph"]


def test_kind7_excludes_raw_text_tag_names():
    # "<script>" is kind 1, so it runs to its end tag, not to the blank line that would end kind 7.
    assert markdown_to_html("<script>\na\n\nb\n") == "<script>\na\n\nb\n"
    # "</style>" is not a kind 1 start and is excluded from kind 7, so it is paragraph text.
    assert kinds(["</style>", "x"]) == ["paragraph"]


# Start rules shared by kinds.
def test_html_block_with_four_spaces_of_indentation_is_indented_code():
    assert kinds(["    <div>"]) == ["code_block"]
    assert "html_block" not in kinds(["    <div>", "x"])


def test_html_start_with_three_spaces_is_html_and_keeps_indentation():
    assert markdown_to_html("   <div>\nx\n") == "   <div>\nx\n"


def test_html_block_content_is_emitted_unescaped():
    assert markdown_to_html('<div title="a&b">\n<x>\n\n') == '<div title="a&b">\n<x>\n'


def test_html_block_keeps_leading_indentation_of_inner_lines():
    assert markdown_to_html("<div>\n    <span>\n\n") == "<div>\n    <span>\n"


def test_markdown_inside_html_block_stays_raw():
    assert markdown_to_html("<div>\n# not heading\n```\n") == "<div>\n# not heading\n```\n"


def test_html_block_is_closed_and_typed_with_kind():
    block = html_blocks(["<!-- x -->"])[0]
    assert block.attrs["kind"] == 2
    assert block.is_open is False
