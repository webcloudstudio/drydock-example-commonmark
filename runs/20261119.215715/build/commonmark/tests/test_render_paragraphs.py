"""Paragraph rendering: ``<p>`` with escaped text, through ``markdown_to_html``."""

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks
from commonmark_core.render import render_html


def test_single_paragraph_renders_p_element_with_newline():
    assert markdown_to_html("hello\n") == "<p>hello</p>\n"


def test_two_paragraphs_render_in_order():
    assert markdown_to_html("aaa\n\nbbb\n") == "<p>aaa</p>\n<p>bbb</p>\n"


def test_multi_line_paragraph_keeps_newline_between_lines():
    assert markdown_to_html("aaa\nbbb\n") == "<p>aaa\nbbb</p>\n"


def test_paragraph_text_is_html_escaped():
    assert markdown_to_html("a < b & c > d\n") == "<p>a &lt; b &amp; c &gt; d</p>\n"


def test_double_quote_is_escaped_as_quot():
    assert markdown_to_html('say "hi"\n') == "<p>say &quot;hi&quot;</p>\n"


def test_single_quote_is_not_escaped():
    assert markdown_to_html("it's\n") == "<p>it's</p>\n"


def test_empty_input_renders_nothing():
    assert markdown_to_html("") == ""


def test_blank_only_input_renders_nothing():
    assert markdown_to_html("\n \n\t\n") == ""


def test_crlf_input_renders_same_as_lf():
    assert markdown_to_html("a\r\nb\r\n") == markdown_to_html("a\nb\n")


def test_leading_spaces_are_not_rendered():
    assert markdown_to_html("   aaa\n bbb\n") == "<p>aaa\nbbb</p>\n"


def test_trailing_spaces_on_final_line_are_not_rendered():
    assert markdown_to_html("ccc   \n") == "<p>ccc</p>\n"


def test_backslash_escape_of_punctuation_yields_the_character():
    assert markdown_to_html("a\\*b\n") == "<p>a*b</p>\n"


def test_render_html_of_parsed_paragraphs_matches_pipeline():
    document = parse_blocks(["aaa", "", "bbb"])
    assert render_html(document) == "<p>aaa</p>\n<p>bbb</p>\n"


def test_render_html_is_idempotent_on_same_document():
    document = parse_blocks(["aaa"])
    assert render_html(document) == render_html(document)
