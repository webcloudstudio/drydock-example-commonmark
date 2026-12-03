"""Inline links: destination and title parsing, the inline-link tail, and the look-for-link procedure."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.inlines import Inline, parse_inlines, render_inlines
from commonmark_core.linkparse import InlineLinkTail, parse_inline_link

REFMAP: dict[str, tuple[str, str]] = {}


def html(markdown: str) -> str:
    return markdown_to_html(markdown)


def inline_html(text: str) -> str:
    return render_inlines(parse_inlines(text, REFMAP))


def nodes(text: str) -> list[Inline]:
    return parse_inlines(text, REFMAP)


def tail(text: str, pos: int = 0) -> InlineLinkTail | None:
    return parse_inline_link(text, pos)


# parse_inline_link: destination forms


def test_bare_destination_ends_at_closing_parenthesis():
    assert tail("(/uri)") == InlineLinkTail(destination="/uri", title=None, end=6)


def test_empty_parentheses_give_empty_destination():
    assert tail("()") == InlineLinkTail(destination="", title=None, end=2)


def test_spaces_only_inside_parentheses_give_empty_destination():
    assert tail("(  )") == InlineLinkTail(destination="", title=None, end=4)


def test_angle_bracket_destination_may_contain_closing_parenthesis():
    assert tail("(<foo)bar>)") == InlineLinkTail(destination="foo)bar", title=None, end=11)


def test_empty_angle_destination_is_empty():
    assert tail("(<>)") == InlineLinkTail(destination="", title=None, end=4)


def test_angle_destination_without_closer_fails():
    assert tail("(<foo)") is None


def test_bare_destination_with_space_fails_without_a_title():
    assert tail("(foo bar)") is None


def test_balanced_parentheses_inside_bare_destination_are_kept():
    assert tail("(foo(bar))") == InlineLinkTail(destination="foo(bar)", title=None, end=10)


def test_unbalanced_open_parenthesis_in_bare_destination_fails():
    assert tail("(foo(bar)") is None


def test_backslash_escaped_parenthesis_is_part_of_bare_destination():
    assert tail(r"(foo\(bar)") == InlineLinkTail(destination="foo(bar", title=None, end=10)


def test_backslash_escapes_are_decoded_in_destination():
    assert tail(r"(a\*b)") == InlineLinkTail(destination="a*b", title=None, end=6)


def test_entity_is_decoded_in_destination():
    assert tail("(&ouml;)") == InlineLinkTail(destination="ö", title=None, end=8)


def test_missing_opening_parenthesis_fails():
    assert tail("/uri)", 0) is None


def test_end_of_text_before_closing_parenthesis_fails():
    assert tail("(/uri") is None


# parse_inline_link: title forms and whitespace


@pytest.mark.parametrize(
    "source, title",
    [
        ('(/u "t")', "t"),
        ("(/u 't')", "t"),
        ("(/u (t))", "t"),
    ],
)
def test_each_title_delimiter_is_accepted(source, title):
    assert tail(source).title == title


def test_title_may_be_empty():
    assert tail('(/u "")') == InlineLinkTail(destination="/u", title="", end=7)


def test_title_escapes_are_decoded():
    assert tail(r'(/u "a\"b")').title == 'a"b'


def test_title_directly_after_destination_without_space_is_not_a_title():
    # Without whitespace the title is part of a bare destination, which then fails at the quote.
    assert tail('(/u"t")') == InlineLinkTail(destination='/u"t"', title=None, end=7)


def test_title_with_no_closing_quote_fails():
    assert tail('(/u "t)') is None


def test_title_followed_by_extra_text_fails():
    assert tail('(/u "t" x)') is None


def test_title_may_span_one_line_ending():
    assert tail('(/u "a\nb")').title == "a\nb"


def test_title_may_not_contain_a_blank_line():
    assert tail('(/u "a\n\nb")') is None


def test_parenthesized_title_may_not_contain_an_unescaped_open_parenthesis():
    assert tail("(/u (a(b)))") is None


def test_whitespace_before_title_may_contain_one_line_ending():
    assert tail('(/u\n"t")') == InlineLinkTail(destination="/u", title="t", end=8)


def test_spaces_and_tabs_surround_destination_and_title():
    assert tail('( \t/u \t"t" \t)') == InlineLinkTail(destination="/u", title="t", end=13)


def test_two_line_endings_of_whitespace_fail():
    assert tail("(\n\n/u)") is None


def test_title_without_destination_is_read_as_bare_destination():
    # The specification has no destination-less title: the quoted text is a bare destination.
    assert tail('( "t")') == InlineLinkTail(destination='"t"', title=None, end=6)


# Parsing link nodes


def test_inline_link_produces_one_link_node_with_text_children():
    (link,) = nodes("[link](/uri)")
    assert link.type == "link"
    assert link.attrs == {"destination": "/uri", "title": None}
    assert [(c.type, c.text) for c in link.children] == [("text", "link")]


def test_link_destination_is_percent_encoded_in_node():
    (link,) = nodes("[a](<my uri>)")
    assert link.attrs["destination"] == "my%20uri"


def test_link_destination_keeps_existing_percent_escape():
    (link,) = nodes("[a](/a%20b)")
    assert link.attrs["destination"] == "/a%20b"


def test_link_destination_encodes_non_ascii():
    (link,) = nodes("[a](/ä)")
    assert link.attrs["destination"] == "/%C3%A4"


def test_link_title_is_stored_decoded():
    (link,) = nodes('[a](/u "x &amp; y")')
    assert link.attrs["title"] == "x & y"


def test_empty_brackets_make_an_empty_link_text():
    (link,) = nodes("[](/u)")
    assert link.children == []


def test_text_before_and_after_link_is_kept_in_order():
    before, link, after = nodes("a [b](/u) c")
    assert (before.type, before.text) == ("text", "a ")
    assert link.type == "link"
    assert (after.type, after.text) == ("text", " c")


# The look-for-link procedure


def test_closing_bracket_without_opener_is_literal():
    assert inline_html("a]b") == "a]b"


def test_opener_without_closer_is_literal():
    assert inline_html("[a") == "[a"


def test_bracket_without_inline_tail_is_literal():
    assert inline_html("[a] b") == "[a] b"


def test_whitespace_between_closing_bracket_and_parenthesis_is_not_a_link():
    assert inline_html("[a] (/u)") == "[a] (/u)"


def test_failed_inline_tail_leaves_brackets_literal():
    assert inline_html("[a](b c)") == "[a](b c)"


def test_link_text_keeps_emphasis_inside():
    assert inline_html("[*a*](/u)") == '<a href="/u"><em>a</em></a>'


def test_link_inside_link_text_is_not_nested_and_outer_brackets_stay_literal():
    assert inline_html("[foo [bar](/u)](/v)") == '[foo <a href="/u">bar</a>](/v)'


def test_link_inside_emphasis_is_still_a_link():
    assert inline_html("*[a](/u)*") == '<em><a href="/u">a</a></em>'


def test_emphasis_opened_inside_link_text_does_not_pair_outside():
    assert inline_html("*[foo*](/uri)") == '*<a href="/uri">foo*</a>'


def test_code_span_binds_tighter_than_link_brackets():
    assert inline_html("[foo`](/uri)`") == "[foo<code>](/uri)</code>"


def test_link_text_grouping_takes_precedence_over_emphasis_grouping():
    assert inline_html("*foo [bar* baz](/u)") == '*foo <a href="/u">bar* baz</a>'


def test_failed_opener_does_not_deactivate_earlier_openers():
    # The first "[" is still active after the inner "[" fails to form a link.
    assert inline_html("[a [b] c](/u)") == '<a href="/u">a [b] c</a>'


# Rendering


def test_link_renders_href_and_title():
    assert html('[link](/uri "title")\n') == '<p><a href="/uri" title="title">link</a></p>\n'


def test_link_without_title_has_no_title_attribute():
    assert html("[link](/uri)\n") == '<p><a href="/uri">link</a></p>\n'


def test_empty_title_is_omitted():
    assert html('[link](/uri "")\n') == '<p><a href="/uri">link</a></p>\n'


def test_empty_destination_renders_empty_href():
    assert html("[link]()\n") == '<p><a href="">link</a></p>\n'


def test_href_ampersand_is_html_escaped():
    assert html("[a](/u?x=1&y=2)\n") == '<p><a href="/u?x=1&amp;y=2">a</a></p>\n'


def test_title_quotes_and_angle_brackets_are_html_escaped():
    assert html('[a](/u "a<b>\\"c\\"")\n') == '<p><a href="/u" title="a&lt;b&gt;&quot;c&quot;">a</a></p>\n'


def test_entity_in_title_is_decoded_then_escaped_once():
    assert html('[a](/u "&amp;")\n') == '<p><a href="/u" title="&amp;">a</a></p>\n'
