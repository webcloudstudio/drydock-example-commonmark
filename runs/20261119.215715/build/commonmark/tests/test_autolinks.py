"""Autolinks: URI and email forms between angle brackets, href encoding and non-matches."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.autolinks import match_autolink
from commonmark_core.inlines import parse_inlines

REFMAP: dict[str, tuple[str, str]] = {}


def parse(text):
    """Read back inline nodes; a link node is (type, destination, [(child type, child text)])."""
    result = []
    for node in parse_inlines(text, REFMAP):
        if node.type == "link":
            children = [(child.type, child.text) for child in node.children]
            result.append(("link", node.attrs["destination"], children))
        else:
            result.append((node.type, node.text))
    return result


def is_autolink(text):
    return match_autolink(text, 0) is not None


# URI autolinks: a valid link and its label


def test_http_uri_autolink_has_uri_as_destination_and_label():
    assert parse("<http://foo.bar.baz>") == [
        ("link", "http://foo.bar.baz", [("text", "http://foo.bar.baz")])
    ]


def test_uri_autolink_node_carries_no_title():
    (node,) = parse_inlines("<http://a.b>", REFMAP)
    assert node.attrs["title"] is None


def test_match_autolink_reports_end_just_past_closing_bracket():
    assert match_autolink("x <http://a.b> y", 2).end == 14


def test_match_autolink_label_is_the_raw_uri():
    assert match_autolink("<irc://foo.bar:2233/baz>", 0).label == "irc://foo.bar:2233/baz"


def test_uppercase_scheme_is_accepted_and_case_preserved():
    assert parse("<MAILTO:FOO@BAR.BAZ>") == [
        ("link", "MAILTO:FOO@BAR.BAZ", [("text", "MAILTO:FOO@BAR.BAZ")])
    ]


def test_scheme_with_plus_dot_and_hyphen_is_accepted():
    assert is_autolink("<a+b.c-d:x>")


def test_scheme_of_two_characters_is_accepted():
    assert is_autolink("<ab:x>")


def test_scheme_of_thirty_two_characters_is_accepted():
    assert is_autolink("<" + "a" * 32 + ":x>")


def test_scheme_of_thirty_three_characters_is_rejected():
    assert not is_autolink("<" + "a" * 33 + ":x>")


def test_one_character_scheme_is_rejected():
    assert not is_autolink("<m:abc>")


def test_scheme_starting_with_a_digit_is_rejected():
    assert not is_autolink("<1ab:x>")


def test_scheme_with_an_underscore_is_rejected():
    assert not is_autolink("<a_b:x>")


def test_uri_may_contain_comma_and_dots_as_path():
    assert is_autolink("<made-up-scheme.ab:foo,bar.baz>")


def test_uri_with_ampersand_escapes_ampersand_in_href_and_label():
    (node,) = parse_inlines("<https://a.b/?q=1&id=2>", REFMAP)
    assert node.attrs["destination"] == "https://a.b/?q=1&id=2"
    assert node.children[0].text == "https://a.b/?q=1&id=2"
    assert markdown_to_html("<https://a.b/?q=1&id=2>\n") == (
        '<p><a href="https://a.b/?q=1&amp;id=2">https://a.b/?q=1&amp;id=2</a></p>\n'
    )


# URI autolinks: characters that are percent-encoded in the href


def test_space_inside_uri_makes_it_not_an_autolink():
    assert not is_autolink("<http://a b>")


def test_control_character_inside_uri_makes_it_not_an_autolink():
    assert not is_autolink("<http://a\x01b>")


def test_backslash_is_percent_encoded_in_href_and_kept_in_label():
    assert parse("<http://a\\b>") == [("link", "http://a%5Cb", [("text", "http://a\\b")])]


def test_brackets_and_backslashes_are_percent_encoded_in_href():
    assert parse("<https://example.com/\\[\\>") == [
        (
            "link",
            "https://example.com/%5C%5B%5C",
            [("text", "https://example.com/\\[\\")],
        )
    ]


def test_backtick_is_percent_encoded_in_href():
    assert parse("<http://a`b>") == [("link", "http://a%60b", [("text", "http://a`b")])]


def test_non_ascii_is_percent_encoded_as_utf8_in_href():
    assert parse("<http://é.example>") == [
        ("link", "http://%C3%A9.example", [("text", "http://é.example")])
    ]


def test_existing_percent_escape_is_not_encoded_again():
    assert parse("<http://a.b/%20x>") == [
        ("link", "http://a.b/%20x", [("text", "http://a.b/%20x")])
    ]


# Email autolinks


def test_email_autolink_has_mailto_destination_and_address_label():
    assert parse("<foo@bar.example.com>") == [
        ("link", "mailto:foo@bar.example.com", [("text", "foo@bar.example.com")])
    ]


def test_email_with_plus_and_mixed_case_is_accepted():
    assert parse("<foo+special@Bar.baz-bar0.com>") == [
        (
            "link",
            "mailto:foo+special@Bar.baz-bar0.com",
            [("text", "foo+special@Bar.baz-bar0.com")],
        )
    ]


def test_email_domain_label_may_not_start_with_hyphen():
    assert not is_autolink("<foo@-bar.com>")


def test_email_domain_label_may_not_end_with_hyphen():
    assert not is_autolink("<foo@bar-.com>")


def test_email_label_longer_than_63_characters_is_rejected():
    label = "a" * 64
    assert not is_autolink("<foo@" + label + ".com>")


def test_email_with_backslash_is_not_an_autolink():
    assert parse("<foo\\+@bar.example.com>") == [("text", "<foo+@bar.example.com>")]


def test_email_without_a_dot_domain_is_still_an_autolink():
    assert is_autolink("<foo@bar>")


# Non-matches stay as escaped text


@pytest.mark.parametrize("text", ["<>", "< https://foo.bar >", "<foo.bar.baz>"])
def test_non_autolink_brackets_are_not_linked(text):
    assert not is_autolink(text)


def test_non_autolink_angle_bracket_renders_escaped():
    assert markdown_to_html("<>\n") == "<p>&lt;&gt;</p>\n"


def test_bare_uri_without_brackets_is_text():
    assert parse("https://example.com") == [("text", "https://example.com")]


def test_bare_email_without_brackets_is_text():
    assert parse("foo@bar.example.com") == [("text", "foo@bar.example.com")]


# Through the whole pipeline


def test_uri_autolink_renders_as_anchor():
    assert markdown_to_html("<http://foo.bar.baz>\n") == (
        '<p><a href="http://foo.bar.baz">http://foo.bar.baz</a></p>\n'
    )


def test_email_autolink_renders_mailto_anchor():
    assert markdown_to_html("<foo@bar.example.com>\n") == (
        '<p><a href="mailto:foo@bar.example.com">foo@bar.example.com</a></p>\n'
    )


def test_autolink_inside_text_keeps_surrounding_text():
    assert markdown_to_html("see <http://a.b> now\n") == (
        '<p>see <a href="http://a.b">http://a.b</a> now</p>\n'
    )
