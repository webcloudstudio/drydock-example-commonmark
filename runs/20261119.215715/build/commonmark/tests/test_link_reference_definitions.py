"""Link reference definitions: linkparse helpers, definition rules and the reference map."""

import pytest

from commonmark_core.blocks import parse_blocks
from commonmark_core.linkparse import (
    normalize_label,
    parse_destination,
    parse_label,
    parse_reference_definitions,
    parse_title,
    process_text,
)

BS = chr(92)


# Labels
def test_label_is_raw_text_between_brackets():
    assert parse_label("[foo]: x", 0) == ("foo", 5)


def test_label_may_span_lines():
    assert parse_label("[foo\nbar]", 0) == ("foo\nbar", 9)


def test_label_with_escaped_bracket_is_allowed():
    assert parse_label("[a" + BS + "]b]", 0) == ("a" + BS + "]b", 6)


@pytest.mark.parametrize("text", ["[a[b]", "[ ]", "[\t\n]", "[foo", "foo]"])
def test_label_rejects_unescaped_brackets_blank_and_unclosed(text):
    assert parse_label(text, 0) is None


def test_label_of_999_characters_is_allowed():
    text = "[" + "a" * 999 + "]"
    assert parse_label(text, 0) == ("a" * 999, 1001)


def test_label_of_1000_characters_is_rejected():
    assert parse_label("[" + "a" * 1000 + "]", 0) is None


# Destinations
def test_bare_destination_ends_at_space():
    assert parse_destination("/url title", 0) == ("/url", 4)


def test_angle_destination_may_be_empty():
    assert parse_destination("<>", 0) == ("", 2)


def test_angle_destination_may_contain_spaces():
    assert parse_destination("<my url>", 0) == ("my url", 8)


def test_angle_destination_rejects_line_ending_and_unescaped_angle():
    assert parse_destination("<a\nb>", 0) is None
    assert parse_destination("<a<b>", 0) is None


def test_bare_destination_allows_balanced_parentheses():
    assert parse_destination("a(b)c", 0) == ("a(b)c", 5)


def test_bare_destination_rejects_unbalanced_parentheses():
    assert parse_destination("a(b", 0) is None


def test_bare_destination_stops_before_unbalanced_closing_parenthesis():
    assert parse_destination("a)b", 0) == ("a", 1)


def test_bare_destination_must_not_be_empty():
    assert parse_destination(" x", 0) is None
    assert parse_destination("", 0) is None


def test_escaped_parenthesis_does_not_count_for_balance():
    assert parse_destination("a" + BS + "(b", 0) == ("a(b", 4)


def test_destination_applies_backslash_escapes():
    assert parse_destination("/a" + BS + "_b", 0) == ("/a_b", 5)


def test_destination_applies_entity_references():
    assert parse_destination("&ouml;", 0) == ("ö", 6)


# Titles
def test_double_quoted_title():
    assert parse_title('"x"', 0) == ("x", 3)


def test_single_quoted_title():
    assert parse_title("'x'", 0) == ("x", 3)


def test_parenthesized_title():
    assert parse_title("(x)", 0) == ("x", 3)


def test_title_escaped_delimiter_is_content():
    assert parse_title('"a' + BS + '"b"', 0) == ('a"b', 6)


def test_parenthesized_title_rejects_unescaped_open_parenthesis():
    assert parse_title("(a(b)", 0) is None


def test_title_rejects_blank_line_inside():
    assert parse_title('"a\n\nb"', 0) is None


def test_unclosed_title_is_rejected():
    assert parse_title('"abc', 0) is None


# Escape and entity processing
def test_escaped_ampersand_does_not_decode_entity():
    assert process_text(BS + "&amp;") == "&amp;"


def test_entity_is_decoded_in_one_pass():
    assert process_text("&ouml;&#35;") == "ö#"


def test_backslash_before_non_punctuation_stays_literal():
    assert process_text(BS + "a") == BS + "a"


# Label normalization
def test_label_normalization_collapses_whitespace_and_casefolds():
    assert normalize_label("  Foo\n  Bar\t") == "foo bar"


def test_label_normalization_is_idempotent():
    once = normalize_label("A  B")
    assert normalize_label(once) == once


# Definition parsing
def test_definition_with_title_on_same_line():
    definitions, rest = parse_reference_definitions('[foo]: /url "title"')
    assert [(d.label, d.destination, d.title) for d in definitions] == [("foo", "/url", "title")]
    assert rest == ""


def test_title_may_follow_destination_on_next_line():
    definitions, rest = parse_reference_definitions('[foo]: /url\n"title"')
    assert definitions[0].title == "title"
    assert rest == ""


def test_definition_without_title_when_title_has_trailing_text():
    definitions, rest = parse_reference_definitions('[foo]: /url\n"title" ok')
    assert definitions[0].title is None
    assert rest == '"title" ok'


def test_trailing_text_after_title_on_same_line_voids_definition():
    definitions, rest = parse_reference_definitions('[foo]: /url "title" ok')
    assert definitions == []
    assert rest == '[foo]: /url "title" ok'


def test_destination_cannot_be_omitted():
    definitions, rest = parse_reference_definitions("[foo]:")
    assert definitions == []
    assert rest == "[foo]:"


def test_definition_may_span_lines_before_destination():
    definitions, rest = parse_reference_definitions("[foo]:\n/url")
    assert [d.destination for d in definitions] == ["/url"]
    assert rest == ""


def test_label_may_span_lines_in_definition():
    definitions, rest = parse_reference_definitions("[\nfoo\n]: /url\nbar")
    assert definitions[0].label == "\nfoo\n"
    assert rest == "bar"


def test_multiple_definitions_are_consumed_in_order():
    definitions, rest = parse_reference_definitions("[a]: /1\n[b]: /2\ntext")
    assert [d.label for d in definitions] == ["a", "b"]
    assert rest == "text"


# Reference map through the block parser
def test_definition_is_added_to_reference_map_and_produces_no_block():
    document = parse_blocks(["[Foo  Bar]: /url 'Title'"])
    assert document.children == []
    assert document.refmap == {"foo bar": ("/url", "Title")}


def test_definition_without_title_maps_to_empty_title():
    assert parse_blocks(["[foo]: /url"]).refmap == {"foo": ("/url", "")}


def test_first_definition_for_a_label_wins():
    document = parse_blocks(["[foo]: /first", "", "[FOO]: /second"])
    assert document.refmap == {"foo": ("/first", "")}


def test_definition_cannot_interrupt_paragraph():
    document = parse_blocks(["foo", "[bar]: /url"])
    assert [child.raw_text for child in document.children] == ["foo\n[bar]: /url"]
    assert document.refmap == {}


def test_definition_may_be_followed_by_paragraph_without_blank_line():
    document = parse_blocks(["[foo]: /url", "bar"])
    assert [child.raw_text for child in document.children] == ["bar"]
    assert document.refmap == {"foo": ("/url", "")}


def test_definition_with_title_failing_on_later_line_keeps_destination():
    document = parse_blocks(["[foo]: /url", '"title" ok'])
    assert document.refmap == {"foo": ("/url", "")}
    assert [child.raw_text for child in document.children] == ['"title" ok']


def test_title_with_blank_line_is_not_a_definition():
    document = parse_blocks(['[foo]: /url "title', "", 'with blank line"'])
    assert document.refmap == {}
    assert [child.raw_text for child in document.children] == [
        '[foo]: /url "title',
        'with blank line"',
    ]


def test_definition_destination_is_stored_after_escape_processing():
    assert parse_blocks(["[x]: /a" + BS + "_b"]).refmap == {"x": ("/a_b", "")}


def test_reference_map_is_empty_for_document_without_definitions():
    assert parse_blocks(["just text"]).refmap == {}


def test_reference_map_build_is_repeatable():
    lines = ["[foo]: /url", "", "[foo]: /other"]
    assert parse_blocks(lines).refmap == parse_blocks(lines).refmap
