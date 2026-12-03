"""Backslash escape helpers: ``unescape_backslashes`` and ``is_escaped``."""

import string

import pytest

from commonmark_core import escapes

BS = chr(92)


@pytest.mark.parametrize("punct", list(string.punctuation))
def test_backslash_before_each_punctuation_yields_the_character(punct):
    assert escapes.unescape_backslashes(BS + punct) == punct


def test_ascii_punctuation_set_matches_string_punctuation():
    assert escapes.ASCII_PUNCTUATION == frozenset(string.punctuation)
    assert len(escapes.ASCII_PUNCTUATION) == 32


@pytest.mark.parametrize("char", list(string.ascii_letters + string.digits + " \t"))
def test_backslash_before_non_punctuation_stays_literal(char):
    assert escapes.unescape_backslashes(BS + char) == BS + char


def test_trailing_backslash_stays_literal():
    assert escapes.unescape_backslashes(BS) == BS


def test_empty_string_is_unchanged():
    assert escapes.unescape_backslashes("") == ""


def test_text_without_backslashes_is_unchanged():
    assert escapes.unescape_backslashes("no escapes here") == "no escapes here"


def test_escaped_backslash_yields_one_backslash():
    assert escapes.unescape_backslashes(BS + BS) == BS


def test_escaped_backslash_does_not_escape_following_character():
    assert escapes.unescape_backslashes(BS + BS + "*") == BS + "*"


def test_three_backslashes_then_punctuation_escapes_only_the_last_pair():
    assert escapes.unescape_backslashes(BS * 3 + "*") == BS + "*"


def test_escape_applies_inside_longer_text():
    assert escapes.unescape_backslashes("foo" + BS + "*" + "bar") == "foo*bar"


def test_multiple_escapes_in_one_string():
    assert escapes.unescape_backslashes(BS + "*a" + BS + "_") == "*a_"


def test_unescape_is_applied_once_not_repeatedly():
    assert escapes.unescape_backslashes(BS + BS + BS + "*") == BS + "*"


def test_is_escaped_true_for_punctuation_after_single_backslash():
    text = "a" + BS + "*" + "b"
    assert escapes.is_escaped(text, 2) is True


def test_is_escaped_false_for_non_punctuation_after_backslash():
    text = "a" + BS + "*" + "b"
    assert escapes.is_escaped(text, 3) is False


def test_is_escaped_false_after_escaped_backslash():
    text = BS + BS + "*"
    assert escapes.is_escaped(text, 2) is False


def test_is_escaped_true_for_backslash_escaped_by_leading_backslash():
    text = BS + BS + "*"
    assert escapes.is_escaped(text, 1) is True


def test_is_escaped_false_for_letter_after_backslash():
    assert escapes.is_escaped(BS + "a", 1) is False


def test_is_escaped_false_for_punctuation_without_backslash():
    assert escapes.is_escaped("*", 0) is False


def test_is_escaped_true_after_three_backslashes():
    assert escapes.is_escaped(BS * 3 + "*", 3) is True


@pytest.mark.parametrize("pos", [-1, 5, 100])
def test_is_escaped_false_for_out_of_range_position(pos):
    assert escapes.is_escaped(BS + "*", pos) is False


def test_is_escaped_false_for_empty_text():
    assert escapes.is_escaped("", 0) is False
