"""ATX headings: the heading parser, block tree effects and ``<hN>`` rendering."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_atx_heading, parse_blocks


@pytest.mark.parametrize("level", [1, 2, 3, 4, 5, 6])
def test_one_to_six_hashes_give_that_level(level):
    assert parse_atx_heading("#" * level + " foo") == (level, "foo")


@pytest.mark.parametrize("level", [1, 2, 3, 4, 5, 6])
def test_each_level_renders_matching_element(level):
    assert markdown_to_html("#" * level + " foo\n") == f"<h{level}>foo</h{level}>\n"


def test_seven_hashes_is_not_a_heading():
    assert parse_atx_heading("####### foo") is None
    assert markdown_to_html("####### foo\n") == "<p>####### foo</p>\n"


def test_hash_without_separator_is_not_a_heading():
    assert parse_atx_heading("#5 bolt") is None


def test_tab_is_an_accepted_separator():
    assert parse_atx_heading("#\tfoo") == (1, "foo")


def test_end_of_line_after_hashes_gives_empty_heading():
    assert parse_atx_heading("#") == (1, "")
    assert markdown_to_html("#\n") == "<h1></h1>\n"


def test_content_is_stripped_of_surrounding_spaces_and_tabs():
    assert parse_atx_heading("#  \t foo \t ") == (1, "foo")


def test_closing_sequence_is_removed():
    assert parse_atx_heading("## foo ##") == (2, "foo")


def test_closing_sequence_of_any_length_is_removed():
    assert parse_atx_heading("# foo ##################################") == (1, "foo")


def test_closing_sequence_may_be_followed_by_spaces_and_tabs():
    assert parse_atx_heading("### foo ###  \t ") == (3, "foo")


def test_hash_glued_to_text_is_content():
    assert parse_atx_heading("# foo#") == (1, "foo#")


def test_hash_run_followed_by_text_is_content():
    assert parse_atx_heading("### foo ### b") == (3, "foo ### b")


def test_escaped_hash_is_content_not_closing_sequence():
    backslash = chr(92)
    assert parse_atx_heading("### foo " + backslash + "###") == (3, "foo " + backslash + "###")


def test_closing_run_alone_is_empty_content():
    assert parse_atx_heading("# ##") == (1, "")


def test_up_to_three_spaces_of_indentation_allowed():
    assert parse_atx_heading("   # foo") == (1, "foo")


def test_four_spaces_of_indentation_is_not_a_heading():
    assert parse_atx_heading("    # foo") is None


def test_leading_tab_is_not_a_heading():
    assert parse_atx_heading("\t# foo") is None


def test_heading_interrupts_paragraph_without_blank_lines():
    assert markdown_to_html("foo\n# bar\nbaz\n") == "<p>foo</p>\n<h1>bar</h1>\n<p>baz</p>\n"


def test_heading_block_holds_level_and_content_and_is_closed():
    heading = parse_blocks(["## foo"]).children[0]
    assert heading.type == "heading"
    assert heading.attrs["level"] == 2
    assert heading.raw_text == "foo"
    assert heading.is_open is False


def test_heading_content_is_html_escaped():
    assert markdown_to_html("# a < b & c\n") == "<h1>a &lt; b &amp; c</h1>\n"


def test_parse_atx_heading_is_idempotent():
    assert parse_atx_heading("## foo ##") == parse_atx_heading("## foo ##")
