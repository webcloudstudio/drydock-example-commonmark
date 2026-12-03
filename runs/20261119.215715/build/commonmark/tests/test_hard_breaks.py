"""Hard line breaks: two trailing spaces or a trailing backslash before a line ending.

Read-back is through ``markdown_to_html`` (the HTML string) and ``parse_inlines`` (the node tree).
Expected values come from the specification and the hard-break feature.
"""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.inlines import parse_inlines

REFMAP: dict[str, tuple[str, str]] = {}


def shape(nodes):
    return [(node.type, node.text, shape(node.children)) for node in nodes]


def para(inner):
    return f"<p>{inner}</p>\n"


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("foo  \nbar", "foo<br />\nbar"),  # spec 636: two trailing spaces
        ("foo\\\nbar", "foo<br />\nbar"),  # spec 637: trailing backslash
        ("foo     \nbar", "foo<br />\nbar"),  # spec 638: more than two spaces, one break
        ("foo  \n     bar", "foo<br />\nbar"),  # spec 639: leading spaces dropped
        ("foo\\\n     bar", "foo<br />\nbar"),  # spec 640: leading spaces dropped after backslash
        ("*foo  \nbar*", "<em>foo<br />\nbar</em>"),  # break inside emphasis
        ("*foo\\\nbar*", "<em>foo<br />\nbar</em>"),
        ("foo\\\\\nbar", "foo\\\nbar"),  # escaped backslash is not a break: a soft break
        ("foo\\\\\\\nbar", "foo\\<br />\nbar"),  # three backslashes: escape, then a break
        ("foo \nbar", "foo\nbar"),  # one trailing space is a soft break
        ("foo\nbar", "foo\nbar"),
        ("foo\t\nbar", "foo\nbar"),  # tabs never make a hard break
    ],
)
def test_hard_break_end_to_end(source, expected):
    assert markdown_to_html(source) == para(expected)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("foo\\", "foo\\"),  # spec 647: a backslash at the end of a paragraph is literal
        ("foo  ", "foo"),  # spec 648: trailing spaces at the end of a paragraph are stripped
        ("foo\\\n", "foo\\"),
    ],
)
def test_no_break_at_the_end_of_a_paragraph(source, expected):
    assert markdown_to_html(source) == para(expected)


def test_backslash_at_end_of_atx_heading_stays_literal():
    # Spec 649.
    assert markdown_to_html("# foo\\") == "<h1>foo\\</h1>\n"


def test_trailing_spaces_at_end_of_atx_heading_are_stripped():
    # Spec 650.
    assert markdown_to_html("## foo  ") == "<h2>foo</h2>\n"


def test_code_span_line_ending_with_spaces_is_a_space_not_a_break():
    # Spec 643: the line ending becomes a space inside a code span.
    assert markdown_to_html("`foo  \nbar`") == para("<code>foo   bar</code>")


def test_code_span_trailing_backslash_stays_literal():
    # Spec 644.
    assert markdown_to_html("`foo\\\nbar`") == para("<code>foo\\ bar</code>")


def test_raw_html_tag_spanning_two_lines_keeps_its_trailing_spaces_verbatim():
    # Spec 645: the tag is passed through unchanged and no break is made.
    assert markdown_to_html('<a href="foo  \nbar">') == para('<a href="foo  \nbar">')


def test_raw_html_tag_spanning_two_lines_keeps_its_backslash_verbatim():
    # Spec 646.
    assert markdown_to_html('<a href="foo\\\nbar">') == para('<a href="foo\\\nbar">')


def test_hard_break_node_is_a_node_between_its_text():
    assert shape(parse_inlines("ab  \ncd", REFMAP)) == [
        ("text", "ab", []),
        ("hard_break", "", []),
        ("text", "cd", []),
    ]


def test_backslash_hard_break_removes_the_backslash_from_text():
    assert shape(parse_inlines("ab\\\ncd", REFMAP)) == [
        ("text", "ab", []),
        ("hard_break", "", []),
        ("text", "cd", []),
    ]


def test_backslash_alone_before_line_ending_leaves_no_empty_text_node():
    assert shape(parse_inlines("\\\ncd", REFMAP)) == [
        ("hard_break", "", []),
        ("text", "cd", []),
    ]


def test_soft_break_node_is_kept_for_a_single_space():
    assert shape(parse_inlines("ab \ncd", REFMAP)) == [
        ("text", "ab", []),
        ("softbreak", "\n", []),
        ("text", "cd", []),
    ]
