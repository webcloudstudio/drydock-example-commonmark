"""Code spans: backtick delimiters, content normalization, literal fallback and precedence."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.codespans import backtick_run_end, match_code_span, normalize_content
from commonmark_core.inlines import parse_inlines

REFMAP: dict[str, tuple[str, str]] = {}


def parse(text):
    """Read back inline nodes as (type, text) pairs."""
    return [(node.type, node.text) for node in parse_inlines(text, REFMAP)]


# Matching a span: delimiters and equal-length closers


def test_single_backtick_pair_yields_code_node():
    assert parse("`foo`") == [("code", "foo")]


def test_double_backtick_delimiters_allow_single_backtick_content():
    assert parse("`` foo ` bar ``") == [("code", "foo ` bar")]


def test_longer_delimiter_allows_shorter_backtick_string_in_content():
    assert parse("```foo``bar```") == [("code", "foo``bar")]


def test_double_backtick_string_inside_single_backtick_opener_is_not_a_closer():
    assert parse("`foo``bar``") == [("text", "`foo"), ("code", "bar")]


def test_shorter_closer_does_not_close_longer_opener():
    assert parse("``foo`") == [("text", "``foo`")]


def test_closer_must_be_a_maximal_run_of_equal_length():
    assert parse("`a``") == [("text", "`a``")]


def test_text_before_and_after_span_is_preserved():
    assert parse("a `b` c") == [("text", "a "), ("code", "b"), ("text", " c")]


def test_two_spans_in_one_line_are_independent():
    assert parse("`a` `b`") == [("code", "a"), ("text", " "), ("code", "b")]


def test_match_code_span_returns_content_and_end_index():
    assert match_code_span("x `ab` y", 2) == ("ab", 6)


def test_match_code_span_without_closer_returns_none():
    assert match_code_span("`ab", 0) is None


def test_backtick_run_end_measures_maximal_run():
    assert backtick_run_end("``a", 0) == 2


def test_backtick_run_end_of_single_backtick_at_end():
    assert backtick_run_end("a`", 1) == 2


# Content normalization


def test_line_ending_inside_span_becomes_space():
    assert parse("`foo\nbar`") == [("code", "foo bar")]


def test_one_space_is_stripped_from_each_side_when_both_are_spaces():
    assert parse("` a `") == [("code", "a")]


def test_only_one_space_is_stripped_from_each_side():
    assert parse("`  a  `") == [("code", " a ")]


def test_space_is_not_stripped_when_only_the_start_is_a_space():
    assert parse("` a`") == [("code", " a")]


def test_space_is_not_stripped_when_only_the_end_is_a_space():
    assert parse("`a `") == [("code", "a ")]


def test_content_of_only_spaces_is_not_stripped():
    assert parse("`  `") == [("code", "  ")]


def test_single_space_content_is_kept():
    assert parse("` `") == [("code", " ")]


def test_non_space_whitespace_is_not_stripped():
    assert parse("` a `") == [("code", " a ")]


def test_interior_spaces_are_not_collapsed():
    assert parse("`a    b`") == [("code", "a    b")]


def test_tab_inside_span_is_kept():
    assert parse("`a\tb`") == [("code", "a\tb")]


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("", ""),
        ("a", "a"),
        (" a ", "a"),
        ("  ", "  "),
        ("a\nb", "a b"),
        (" \n ", "   "),
    ],
)
def test_normalize_content_applies_specification_rules(raw, expected):
    assert normalize_content(raw) == expected


# Content is literal: no escapes, no entities


def test_backslash_before_backtick_does_not_escape_the_closer():
    assert parse("`foo\\`bar`") == [("code", "foo\\"), ("text", "bar`")]


def test_backslash_is_literal_inside_span():
    assert parse("`a\\b`") == [("code", "a\\b")]


def test_entity_reference_is_not_decoded_inside_span():
    assert parse("`&amp;`") == [("code", "&amp;")]


# Literal fallback when no equal-length closer exists


def test_unmatched_single_backtick_is_literal():
    assert parse("`") == [("text", "`")]


def test_unmatched_double_backtick_string_is_literal_as_a_whole():
    assert parse("``foo") == [("text", "``foo")]


def test_unmatched_opener_before_a_later_span_stays_literal():
    assert parse("`a ``b``") == [("text", "`a "), ("code", "b")]


def test_escaped_backtick_does_not_open_a_span():
    assert parse("\\`a`") == [("text", "`a`")]


# Precedence: the leftmost construct wins


def test_code_span_swallows_an_emphasis_marker_inside_it():
    assert parse("`*a*`") == [("code", "*a*")]


def test_code_span_swallows_link_brackets_inside_it():
    assert parse("`[a](b)`") == [("code", "[a](b)")]


def test_code_span_starting_before_angle_bracket_wins_over_autolink():
    assert parse("`<http://a.b>`") == [("code", "<http://a.b>")]


def test_autolink_starting_before_backtick_takes_the_backtick_as_its_text():
    nodes = parse_inlines("<http://a.b`>`", REFMAP)
    assert [node.type for node in nodes] == ["link", "text"]
    assert nodes[1].text == "`"


# Rendering, through the whole pipeline


def test_code_span_renders_as_code_element():
    assert markdown_to_html("`foo`\n") == "<p><code>foo</code></p>\n"


def test_code_span_content_is_html_escaped():
    assert markdown_to_html("`<a>`\n") == "<p><code>&lt;a&gt;</code></p>\n"


def test_code_span_quotes_are_html_escaped():
    assert markdown_to_html('`"x"`\n') == "<p><code>&quot;x&quot;</code></p>\n"


def test_code_span_with_line_ending_renders_with_spaces():
    assert markdown_to_html("``\nfoo\nbar  \nbaz\n``\n") == "<p><code>foo bar   baz</code></p>\n"


def test_unmatched_backtick_renders_as_text():
    assert markdown_to_html("a ` b\n") == "<p>a ` b</p>\n"
