"""Raw inline HTML: spec grammar for tags, comments, PIs, declarations and CDATA, passed verbatim."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.inlines import parse_inlines
from commonmark_core.rawhtml import match_html_tag

REFMAP: dict[str, tuple[str, str]] = {}


def parse(text):
    """Read back inline nodes as (type, text) pairs; link nodes are shown by type only."""
    return [(node.type, node.text) for node in parse_inlines(text, REFMAP)]


def matches(text):
    """True when a raw HTML construct starts at index 0 and spans the whole text."""
    return match_html_tag(text, 0) == len(text)


# Open tags


def test_simple_open_tag_is_html_node():
    assert parse("<a>") == [("html", "<a>")]


def test_open_tag_with_quoted_attribute_is_html_node():
    assert parse('<a href="x">') == [("html", '<a href="x">')]


def test_self_closing_tag_is_html_node():
    assert parse("<a/>") == [("html", "<a/>")]


def test_space_before_self_closing_slash_is_allowed():
    assert parse("<a  /><b2\n data=\"foo\" >") == [
        ("html", "<a  />"),
        ("html", '<b2\n data="foo" >'),
    ]


def test_whitespace_with_one_line_ending_is_allowed_inside_tag():
    assert matches("<a\nb>")


def test_two_line_endings_inside_tag_are_not_allowed():
    assert not matches("<a\n\nb>")


def test_tag_name_may_contain_hyphens():
    assert matches("<my-elem>")


def test_tag_name_must_start_with_a_letter():
    assert not matches("<1a>")


def test_tag_name_may_not_start_with_underscore():
    assert not matches("<_a>")


def test_attribute_name_may_start_with_underscore_or_colon():
    assert matches("<a _x:y.z-w=1 :b>")


def test_attribute_name_may_not_start_with_digit():
    assert not matches("<a 1b>")


def test_attribute_without_value_is_allowed():
    assert matches("<input disabled>")


def test_unquoted_attribute_value_is_allowed():
    assert matches("<a b=c>")


def test_single_quoted_attribute_value_may_contain_double_quote():
    assert matches("<a t='\"x\"'>")


def test_double_quoted_attribute_value_may_span_a_line_ending():
    assert matches('<a t="x\ny">')


def test_unquoted_attribute_value_may_not_contain_double_quote():
    assert not matches('<a b=c"d>')


def test_unquoted_attribute_value_may_not_contain_equals():
    assert not matches("<a b=c=d>")


def test_unquoted_attribute_value_may_not_contain_backtick():
    assert not matches("<a b=`x`>")


def test_attribute_value_spec_allows_spaces_around_equals():
    assert matches('<a b = "c">')


def test_attribute_needs_whitespace_before_its_name():
    assert not matches('<a b="c"d>')


def test_attribute_with_unclosed_quote_is_not_a_tag():
    assert not matches('<a b="c>')


# Closing tags


def test_closing_tag_is_html_node():
    assert parse("</a>") == [("html", "</a>")]


def test_closing_tag_allows_trailing_whitespace_before_bracket():
    assert matches("</a  >")


def test_closing_tag_allows_one_line_ending_before_bracket():
    assert matches("</a\n>")


def test_closing_tag_with_attribute_is_not_html():
    assert not matches("</a b>")


def test_closing_tag_name_must_start_with_a_letter():
    assert not matches("</1>")


# Comments


def test_empty_comment_form_is_recognized():
    assert matches("<!-->")


def test_hyphen_comment_form_is_recognized():
    assert matches("<!--->")


def test_comment_with_hyphens_is_recognized():
    assert matches("<!---->")


def test_comment_text_may_span_a_line_ending():
    assert matches("<!-- a\n-- b -->")


def test_comment_ends_at_first_closing_string():
    assert match_html_tag("<!-- a --> b -->", 0) == len("<!-- a -->")


def test_unterminated_comment_is_not_html():
    assert not matches("<!-- x")


def test_comment_is_passed_through_verbatim():
    assert parse("<!-- a -- b -->") == [("html", "<!-- a -- b -->")]


# Processing instructions, declarations and CDATA


def test_processing_instruction_is_html_node():
    assert parse("<?php echo ?>") == [("html", "<?php echo ?>")]


def test_unterminated_processing_instruction_is_not_html():
    assert not matches("<? x")


def test_declaration_is_html_node():
    assert parse("<!DOCTYPE html>") == [("html", "<!DOCTYPE html>")]


def test_declaration_needs_an_ascii_letter_after_bang():
    assert not matches("<!1x>")


def test_cdata_section_is_html_node():
    assert parse("<![CDATA[x]]>") == [("html", "<![CDATA[x]]>")]


def test_cdata_section_ends_at_first_closing_string():
    assert match_html_tag("<![CDATA[a]]>b]]>", 0) == len("<![CDATA[a]]>")


# Escapes and entities are not processed inside tags


def test_backslash_is_literal_inside_attribute():
    assert parse('<a href="\\*">') == [("html", '<a href="\\*">')]


def test_entity_reference_inside_attribute_is_preserved():
    assert parse('<a title="&amp;">') == [("html", '<a title="&amp;">')]


def test_backslash_cannot_escape_closing_quote_of_attribute():
    # The value ends at the quote after the backslash, so "d" follows with no whitespace.
    assert not matches('<a b="c\\"d">')


def test_backslash_before_closing_quote_still_closes_the_value():
    assert matches('<a b="c\\">')


# Non-matching angle brackets are escaped text


def test_angle_bracket_without_construct_is_escaped_text():
    assert parse("a < b") == [("text", "a < b")]


def test_numeric_tag_name_stays_text():
    assert parse("<1>") == [("text", "<1>")]


def test_unfinished_tag_stays_text():
    assert parse("<a") == [("text", "<a")]


# Through the whole pipeline


def test_inline_html_is_passed_through_unescaped():
    assert markdown_to_html("a <b>x</b> c\n") == "<p>a <b>x</b> c</p>\n"


def test_inline_html_with_newline_inside_tag_keeps_the_line_ending():
    assert markdown_to_html("<a\nb>\n") == "<p><a\nb></p>\n"


def test_escaped_text_around_html_is_still_processed():
    assert markdown_to_html("a\\* <b>x</b>\n") == "<p>a* <b>x</b></p>\n"


def test_non_matching_angle_bracket_renders_as_entity():
    assert markdown_to_html("1 <2\n") == "<p>1 &lt;2</p>\n"


# A line starting with these openers is an HTML block, so the inline case needs a leading word.
@pytest.mark.parametrize("text", ["<!--", "<?", "<![CDATA["])
def test_unterminated_construct_mid_paragraph_renders_escaped(text):
    assert markdown_to_html("a " + text + "\n") == "<p>a " + text.replace("<", "&lt;") + "</p>\n"
