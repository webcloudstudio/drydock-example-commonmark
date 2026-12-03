"""HTML escaping and URL encoding helpers."""

import html
import urllib.parse

import pytest

from commonmark_core.textutil import encode_url, escape_html

BACKSLASH = chr(92)
QUOTE = chr(34)


def test_escape_html_replaces_special_characters():
    assert escape_html("a<b>&" + QUOTE + "c") == "a&lt;b&gt;&amp;&quot;c"


def test_escape_html_empty_string():
    assert escape_html("") == ""


def test_escape_html_leaves_plain_text_unchanged():
    assert escape_html("plain text 123") == "plain text 123"


def test_escape_html_does_not_escape_single_quote():
    assert escape_html("it's") == "it's"


def test_escape_html_escapes_ampersand_once():
    assert escape_html("&amp;") == "&amp;amp;"


def test_escape_html_round_trips_through_unescape():
    text = "a<b>&" + QUOTE + "c"
    escaped = escape_html(text)
    assert "<" not in escaped and ">" not in escaped
    assert html.unescape(escaped) == text


def test_encode_url_round_trips_through_unquote():
    url = "/a b" + BACKSLASH + "c"
    encoded = encode_url(url)
    assert " " not in encoded and BACKSLASH not in encoded
    assert urllib.parse.unquote(encoded) == url


def test_encode_url_encodes_space_and_backslash():
    assert encode_url("a b" + BACKSLASH + "c") == "a%20b%5Cc"


def test_encode_url_encodes_non_ascii_as_utf8_percent_bytes():
    assert encode_url("é") == "%C3%A9"


def test_encode_url_leaves_existing_percent_escapes_alone():
    assert encode_url("%41%2f") == "%41%2f"


def test_encode_url_encodes_lone_percent():
    assert encode_url("100%") == "100%25"
    assert encode_url("%zz") == "%25zz"


def test_encode_url_keeps_structural_delimiters():
    url = "https://example.com/a?b=c&d=e#frag"
    assert encode_url(url) == url


def test_encode_url_encodes_quotes_and_angle_brackets():
    assert encode_url('"<>') == "%22%3C%3E"


def test_encode_url_empty_string():
    assert encode_url("") == ""


def test_encode_url_is_idempotent_on_its_own_output():
    once = encode_url("a b" + BACKSLASH + "é%41")
    assert encode_url(once) == once


@pytest.mark.parametrize("url", ["/a b", "x" + BACKSLASH + "y", "héllo wörld", "%", "a%2"])
def test_encode_url_round_trips_for_non_structural_inputs(url):
    assert urllib.parse.unquote(encode_url(url)) == url


def test_encode_url_encodes_square_brackets():
    assert encode_url("[a]") == "%5Ba%5D"


def test_encode_url_encodes_backtick():
    assert encode_url("a`b") == "a%60b"
