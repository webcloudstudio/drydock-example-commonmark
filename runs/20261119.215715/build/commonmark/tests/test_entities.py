"""Entity and numeric character reference decoding."""

import pytest
from html.entities import html5

from commonmark_core import entities

REPLACEMENT = chr(0xFFFD)


def test_named_entity_decodes_with_correct_end_index():
    assert entities.decode_entity_at("a &amp; b", 2) == ("&", 7)


def test_named_entity_mapping_to_multiple_code_points_decodes():
    assert entities.decode_entity_at("&ngE;", 0) == (html5["ngE;"], 5)


def test_named_entity_without_semicolon_is_literal():
    assert entities.decode_entity_at("&amp ", 0) is None


def test_named_entity_not_in_table_is_literal():
    assert entities.decode_entity_at("&MadeUpEntity;", 0) is None


def test_empty_name_is_literal():
    assert entities.decode_entity_at("&;", 0) is None


def test_named_lookup_is_case_sensitive():
    assert entities.decode_entity_at("&AMP;", 0) == ("&", 5)
    assert entities.decode_entity_at("&Amp;", 0) is None


def test_name_containing_non_alphanumeric_is_literal():
    assert entities.decode_entity_at("&am-p;", 0) is None


def test_position_not_at_ampersand_is_literal():
    assert entities.decode_entity_at("amp;", 0) is None


@pytest.mark.parametrize("pos", [-1, 3, 50])
def test_out_of_range_position_is_literal(pos):
    assert entities.decode_entity_at("&amp;", pos) is None


def test_lone_ampersand_at_end_is_literal():
    assert entities.decode_entity_at("&", 0) is None


@pytest.mark.parametrize("code_point", [35, 1234, 992, 65, 1114111])
def test_decimal_reference_decodes_to_character(code_point):
    source = f"&#{code_point};"
    assert entities.decode_entity_at(source, 0) == (chr(code_point), len(source))


@pytest.mark.parametrize("code_point", [34, 3334, 3243])
@pytest.mark.parametrize("marker", ["&#x", "&#X"])
@pytest.mark.parametrize("case", [str.lower, str.upper])
def test_hex_reference_decodes_in_either_marker_and_digit_case(code_point, marker, case):
    source = marker + case(format(code_point, "x")) + ";"
    assert entities.decode_entity_at(source, 0) == (chr(code_point), len(source))


@pytest.mark.parametrize("code_point", [0, 0xD800, 0xDFFF, 0x110000, 9999999])
def test_invalid_decimal_code_point_becomes_replacement(code_point):
    source = f"&#{code_point};"
    assert entities.decode_entity_at(source, 0) == (REPLACEMENT, len(source))


def test_hex_above_max_code_point_becomes_replacement():
    assert entities.decode_entity_at("&#x110000;", 0) == (REPLACEMENT, len("&#x110000;"))


def test_zero_hex_becomes_replacement():
    assert entities.decode_entity_at("&#x0;", 0) == (REPLACEMENT, 5)


def test_leading_zeros_within_digit_limit_are_accepted():
    assert entities.decode_entity_at("&#0000065;", 0) == ("A", 10)


@pytest.mark.parametrize(
    "bad",
    ["&#87654321;", "&#;", "&#x;", "&#x1234567;", "&#abcdef0;", "&x;", "&#35"],
)
def test_malformed_numeric_reference_is_literal(bad):
    assert entities.decode_entity_at(bad, 0) is None


def test_numeric_reference_at_end_of_text_without_digits_is_literal():
    assert entities.decode_entity_at("&#", 0) is None


def test_unescape_replaces_valid_references_in_string():
    names = ("ouml;", "amp;", "ngE;")
    source = " ".join("&" + name for name in names)
    expected = " ".join(html5[name] for name in names)
    assert entities.unescape_entities(source) == expected


def test_unescape_leaves_invalid_references_untouched():
    invalid = "&copy &MadeUpEntity; &#; plain"
    assert entities.unescape_entities(invalid) == invalid


def test_unescape_replaces_numeric_and_named_together():
    assert entities.unescape_entities("&#35;&amp;&#x41;") == "#&A"


def test_unescape_of_empty_string_is_empty():
    assert entities.unescape_entities("") == ""


def test_unescape_of_text_without_ampersand_is_unchanged():
    assert entities.unescape_entities("plain text") == "plain text"


def test_unescape_is_single_pass_so_decoded_output_is_not_decoded_again():
    # "&amp;amp;" decodes once to "&amp;", not to "&".
    assert entities.unescape_entities("&amp;amp;") == "&amp;"


def test_every_semicolon_terminated_html5_name_decodes_to_its_value():
    for key, value in html5.items():
        if not key.endswith(";"):
            continue
        source = "ab&" + key + "cd"
        assert entities.decode_entity_at(source, 2) == (value, 2 + 1 + len(key)), key


def test_every_name_without_semicolon_is_literal():
    for key in html5:
        if key.endswith(";"):
            continue
        assert entities.decode_entity_at("&" + key + " ", 0) is None, key
