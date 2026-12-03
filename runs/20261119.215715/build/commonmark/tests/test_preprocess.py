"""Input normalization and line splitting."""

import pytest

from commonmark_core.preprocess import normalize_input, split_lines


def test_normalize_input_replaces_nul_with_replacement_character():
    assert normalize_input("a\x00b") == "a�b"


def test_normalize_input_leaves_text_without_nul_unchanged():
    assert normalize_input("abc") == "abc"


def test_normalize_input_empty_string():
    assert normalize_input("") == ""


def test_normalize_input_is_idempotent():
    once = normalize_input("\x00\x00")
    assert normalize_input(once) == once


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", []),
        ("one", ["one"]),
        ("a\nb", ["a", "b"]),
        ("a\r\nb", ["a", "b"]),
        ("a\rb", ["a", "b"]),
        ("a\r\rb", ["a", "", "b"]),
        ("a\n\nb", ["a", "", "b"]),
        ("a\n", ["a"]),
        ("a\r\n", ["a"]),
        ("a\r", ["a"]),
        ("\n", [""]),
        ("\r\n", [""]),
        ("a\n\n", ["a", ""]),
        ("a\r\n\r\n", ["a", ""]),
    ],
)
def test_split_lines_splits_on_lf_cr_and_crlf(text, expected):
    assert split_lines(text) == expected


def test_split_lines_keeps_leading_and_trailing_whitespace_within_a_line():
    assert split_lines("  a  \n\tb") == ["  a  ", "\tb"]


def test_split_lines_crlf_is_one_terminator_not_two():
    assert split_lines("a\r\nb\r\nc") == ["a", "b", "c"]


def test_split_lines_keeps_text_without_terminator_as_final_line():
    assert split_lines("only") == ["only"]
