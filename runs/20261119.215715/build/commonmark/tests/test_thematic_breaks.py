"""Thematic breaks: the shared predicate, block tree effects and ``<hr />`` rendering."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import is_thematic_break, parse_blocks


@pytest.mark.parametrize("char", ["-", "_", "*"])
@pytest.mark.parametrize(
    "template",
    ["MMM", "M" * 30, "M M M", " M M M  ", "  M M M", "M\tM\tM"],
)
def test_predicate_accepts_marker_runs_with_optional_spacing(char, template):
    line = template.replace("M", char)
    assert is_thematic_break(line) is True


@pytest.mark.parametrize("line", ["**", "--", "-*-", "+++", "a---", "---a", "    ---", "\t---"])
def test_predicate_rejects_short_mixed_extra_text_and_indented_lines(line):
    assert is_thematic_break(line) is False


def test_predicate_accepts_three_spaces_of_indentation():
    assert is_thematic_break("   ***") is True


def test_predicate_accepts_trailing_spaces_and_tabs():
    assert is_thematic_break("***  \t") is True


def test_break_renders_as_hr_element():
    assert markdown_to_html("***\n") == "<hr />\n"


def test_break_between_paragraphs_needs_no_blank_lines():
    document = parse_blocks(["foo", "***", "bar"])
    assert [child.type for child in document.children] == [
        "paragraph",
        "thematic_break",
        "paragraph",
    ]


def test_break_closes_open_paragraph_with_its_own_text():
    assert markdown_to_html("foo\n***\nbar\n") == "<p>foo</p>\n<hr />\n<p>bar</p>\n"


def test_break_block_is_closed_and_has_no_children():
    breaks = parse_blocks(["---"]).children
    assert breaks[0].is_open is False
    assert breaks[0].children == []


def test_line_with_other_characters_stays_paragraph_text():
    assert markdown_to_html("_ - *\n") == "<p>_ - *</p>\n"


def test_predicate_gives_same_answer_on_repeated_calls():
    assert is_thematic_break("***") is True
    assert is_thematic_break("***") is True
