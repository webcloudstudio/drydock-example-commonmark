"""Block parser core: paragraphs, blank lines, and the paragraph block tree.

Each test acts on ``parse_blocks``, then reads the block tree back: child types, parent links,
open flags and ``raw_text``.
"""

import pytest

from commonmark_core.blocks import Block, Document, parse_blocks


def paragraph_texts(lines):
    return [child.raw_text for child in parse_blocks(lines).children]


def test_empty_input_gives_empty_document():
    document = parse_blocks([])
    assert isinstance(document, Document)
    assert document.children == []


def test_only_blank_lines_give_empty_document():
    assert parse_blocks(["", "   ", "\t", " \t "]).children == []


def test_single_line_is_one_paragraph():
    document = parse_blocks(["hello"])
    assert [child.type for child in document.children] == ["paragraph"]
    assert document.children[0].raw_text == "hello"


def test_consecutive_lines_join_into_one_paragraph_with_newlines():
    assert paragraph_texts(["aaa", "bbb", "ccc"]) == ["aaa\nbbb\nccc"]


def test_one_blank_line_separates_paragraphs():
    assert paragraph_texts(["aaa", "", "bbb"]) == ["aaa", "bbb"]


def test_many_blank_lines_separate_paragraphs_without_empty_blocks():
    document = parse_blocks(["aaa", "", "", "", "bbb"])
    assert [child.type for child in document.children] == ["paragraph", "paragraph"]


def test_leading_and_trailing_blank_lines_are_ignored():
    assert paragraph_texts(["", " ", "aaa", "", "\t"]) == ["aaa"]


def test_whitespace_only_line_closes_paragraph():
    assert paragraph_texts(["aaa", "   ", "bbb"]) == ["aaa", "bbb"]


def test_tab_only_line_is_blank():
    assert paragraph_texts(["aaa", "\t", "bbb"]) == ["aaa", "bbb"]


def test_leading_spaces_removed_from_each_line():
    assert paragraph_texts(["  aaa", " bbb"]) == ["aaa\nbbb"]


def test_leading_tabs_removed_from_each_line():
    # A tab-indented first line with no open paragraph is indented code, so the paragraph starts
    # on the unindented line and the tab-indented continuation is stripped.
    assert paragraph_texts(["aaa", "\tbbb", "\t\tccc"]) == ["aaa\nbbb\nccc"]


def test_continuation_line_indented_any_amount_is_stripped():
    lines = ["aaa", " " * 40 + "bbb", " " * 7 + "ccc"]
    assert paragraph_texts(lines) == ["aaa\nbbb\nccc"]


def test_first_line_indented_three_spaces_is_paragraph():
    assert paragraph_texts(["   aaa", "bbb"]) == ["aaa\nbbb"]


def test_first_line_indented_four_spaces_starts_indented_code_not_paragraph():
    document = parse_blocks(["    aaa"])
    assert [child.type for child in document.children] == ["code_block"]
    assert document.children[0].raw_text == "aaa\n"


def test_trailing_spaces_of_final_line_removed():
    assert paragraph_texts(["ccc  "]) == ["ccc"]


def test_trailing_tabs_of_final_line_removed():
    assert paragraph_texts(["ccc\t \t"]) == ["ccc"]


def test_trailing_spaces_of_interior_line_kept_for_hard_breaks():
    assert paragraph_texts(["foo  ", "baz"]) == ["foo  \nbaz"]


def test_paragraph_text_inside_line_is_unchanged():
    assert paragraph_texts(["a  b\tc"]) == ["a  b\tc"]


def test_paragraph_blocks_are_closed_and_parented_to_document():
    document = parse_blocks(["aaa", "", "bbb"])
    for child in document.children:
        assert isinstance(child, Block)
        assert child.parent is document
        assert child.is_open is False
    assert document.is_open is False


def test_paragraph_children_list_is_empty():
    document = parse_blocks(["aaa"])
    assert document.children[0].children == []


def test_parse_blocks_does_not_mutate_input_lines():
    lines = ["  aaa  ", ""]
    snapshot = list(lines)
    parse_blocks(lines)
    assert lines == snapshot


def test_parsing_same_lines_twice_gives_same_paragraphs():
    lines = ["  aaa", " bbb", "", "ccc  "]
    assert paragraph_texts(lines) == paragraph_texts(lines)


@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        (["a", "b", "", "c"], ["a\nb", "c"]),
        (["", "a", "", ""], ["a"]),
        (["a"], ["a"]),
    ],
)
def test_paragraph_boundaries(lines, expected):
    assert paragraph_texts(lines) == expected
