"""Emphasis and strong emphasis: delimiter flanking, the delimiter stack and process emphasis.

End-to-end cases read back the HTML from ``markdown_to_html``; structural cases read back the
inline node tree from ``parse_inlines``. Expected values come from the specification.
"""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.emphasis import Delimiter, DelimiterStack, delimiter_flags, process_emphasis
from commonmark_core.inlines import Inline, parse_inlines

REFMAP: dict[str, tuple[str, str]] = {}


def shape(nodes):
    """Recursive read-back view of inline nodes as (type, text, children) tuples."""
    return [(node.type, node.text, shape(node.children)) for node in nodes]


def html(text):
    return markdown_to_html(text)


def para(inner):
    return f"<p>{inner}</p>\n"


# Flanking flags for a single run, straight from the rules in the feature specification.


@pytest.mark.parametrize(
    ("char", "before", "after", "expected"),
    [
        ("*", None, "a", (True, False)),  # start of text counts as whitespace
        ("*", "a", None, (False, True)),  # end of text counts as whitespace
        ("*", " ", "a", (True, False)),
        ("*", "a", " ", (False, True)),
        ("*", "a", "a", (True, True)),
        ("*", "a", "!", (False, True)),  # followed by punctuation, preceded by a letter: not left
        ("*", "!", "a", (True, False)),
        ("*", " ", "!", (True, False)),  # followed by punctuation but preceded by whitespace
        ("*", " ", "a", (True, False)),  # non-breaking space is Unicode whitespace
        ("*", "a", "→", (False, True)),  # arrow is a Unicode symbol, i.e. punctuation
        ("_", "a", "a", (False, False)),  # intraword underscore neither opens nor closes
        ("_", None, "a", (True, False)),
        ("_", "a", None, (False, True)),
        ("_", "!", "a", (True, False)),  # both flanking, preceded by punctuation: can open
        ("_", "a", "!", (False, True)),  # both flanking, followed by punctuation: can close
    ],
)
def test_flanking_flags(char, before, after, expected):
    assert delimiter_flags(char, before, after) == expected


# End-to-end emphasis from the specification examples and their close relatives.


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("*foo bar*", "<em>foo bar</em>"),  # spec 352
        ("a * foo bar*", "a * foo bar*"),  # spec 353: opener followed by whitespace
        ("a*\"foo\"*", "a*&quot;foo&quot;*"),  # spec 354: not left-flanking
        ("foo*bar*", "foo<em>bar</em>"),  # spec 357: intraword with asterisks
        ("5*6*78", "5<em>6</em>78"),  # spec 358
        ("_foo bar_", "<em>foo bar</em>"),  # spec 359
        ("foo_bar_", "foo_bar_"),  # spec 362: no underscore emphasis inside a word
        ("_foo*", "_foo*"),  # mismatched delimiter characters never pair
        ("**foo bar**", "<strong>foo bar</strong>"),  # spec 380
        ("***foo***", "<em><strong>foo</strong></em>"),  # spec 469
        ("*foo **bar** baz*", "<em>foo <strong>bar</strong> baz</em>"),  # nested strong
        ("*foo**bar*", "<em>foo**bar</em>"),  # the multiple-of-3 rule defers a bad pair
        ("*foo\nbar*", "<em>foo\nbar</em>"),  # spec 407: emphasis across a line ending
        ("*foo*bar", "<em>foo</em>bar"),
        ("foo ** bar", "foo ** bar"),  # no closer, no emphasis
        ("*foo", "*foo"),  # unmatched opener is literal text
        ("foo***", "foo***"),  # leftover delimiters are literal text
    ],
)
def test_emphasis_end_to_end(source, expected):
    assert html(source) == para(expected)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("*foo <a>x</a>*", "<em>foo <a>x</a></em>"),  # raw HTML binds tighter than emphasis
        ("*a `*` b*", "<em>a <code>*</code> b</em>"),  # code span binds tighter than emphasis
        ("*foo&ast;bar*", "<em>foo*bar</em>"),  # an entity is text, not a delimiter
        ("\\*not*", "*not*"),  # an escaped asterisk is not a delimiter
    ],
)
def test_tighter_constructs_are_not_delimiters(source, expected):
    assert html(source) == para(expected)


def test_strong_span_nests_inside_emphasis_across_adjacent_runs():
    # The double run pairs with the adjacent double run, leaving the single outer pair intact.
    assert html("*foo**bar**baz*") == para("<em>foo<strong>bar</strong>baz</em>")


def test_four_openers_and_one_closer_leave_three_literal_asterisks():
    # Spec 447: the closer uses one of the four openers; three remain literal.
    assert html("****foo*") == para("***<em>foo</em>")


def test_triple_asterisks_nest_emphasis_around_strong_emphasis():
    assert shape(parse_inlines("***foo***", REFMAP)) == [
        ("emph", "", [("strong", "", [("text", "foo", [])])])
    ]


def test_strong_emphasis_has_a_strong_node_with_children():
    assert shape(parse_inlines("**ab**", REFMAP)) == [("strong", "", [("text", "ab", [])])]


def test_leftover_delimiters_are_text_nodes_with_their_characters():
    assert shape(parse_inlines("a*b", REFMAP)) == [("text", "a*b", [])]


def test_plain_text_without_delimiters_is_unchanged_by_emphasis_processing():
    assert shape(parse_inlines("plain words", REFMAP)) == [("text", "plain words", [])]


def test_emphasis_node_is_built_after_its_opener_text():
    nodes = parse_inlines("x*y*", REFMAP)
    assert shape(nodes) == [("text", "x", []), ("emph", "", [("text", "y", [])])]


# The delimiter stack and the process emphasis procedure, exercised directly.


def _entry(char, original, can_open, can_close):
    node = Inline(type="text", text=char * original)
    return Delimiter(
        char=char,
        node=node,
        original=original,
        count=original,
        can_open=can_open,
        can_close=can_close,
    )


def _wrap(kind, children):
    return Inline(type=kind, children=children)


def test_delimiter_stack_push_keeps_input_order():
    stack = DelimiterStack()
    first = stack.push(_entry("*", 1, True, False))
    second = stack.push(_entry("_", 1, False, True))
    assert list(stack) == [first, second]


def test_delimiter_stack_remove_unlinks_from_either_end():
    stack = DelimiterStack()
    first = stack.push(_entry("*", 1, True, False))
    middle = stack.push(_entry("*", 1, True, True))
    last = stack.push(_entry("*", 1, False, True))
    stack.remove(middle)
    assert list(stack) == [first, last]
    stack.remove(first)
    stack.remove(last)
    assert list(stack) == []


def test_process_emphasis_with_no_closer_leaves_nodes_unchanged():
    stack = DelimiterStack()
    opener = _entry("*", 1, True, False)
    opener.node = Inline(type="text", text="*")
    nodes = [opener.node, Inline(type="text", text="a")]
    stack.push(opener)
    process_emphasis(stack, nodes, None, _wrap)
    assert [(node.type, node.text) for node in nodes] == [("text", "*"), ("text", "a")]
    assert list(stack) == []


def test_process_emphasis_wraps_matched_pair_and_empties_the_stack():
    stack = DelimiterStack()
    open_node = Inline(type="text", text="*")
    text_node = Inline(type="text", text="a")
    close_node = Inline(type="text", text="*")
    nodes = [open_node, text_node, close_node]
    stack.push(Delimiter("*", open_node, 1, 1, True, False))
    stack.push(Delimiter("*", close_node, 1, 1, False, True))
    process_emphasis(stack, nodes, None, _wrap)
    assert shape(nodes) == [("emph", "", [("text", "a", [])])]
    assert list(stack) == []


def test_process_emphasis_above_a_bottom_leaves_the_bottom_on_the_stack():
    # The link story calls process_emphasis with a bracket entry as the bottom of the stack.
    stack = DelimiterStack()
    bracket_node = Inline(type="text", text="[")
    bracket = stack.push(Delimiter("[", bracket_node, 1, 1, False, False))
    open_node = Inline(type="text", text="*")
    close_node = Inline(type="text", text="*")
    nodes = [bracket_node, open_node, Inline(type="text", text="a"), close_node]
    stack.push(Delimiter("*", open_node, 1, 1, True, False))
    stack.push(Delimiter("*", close_node, 1, 1, False, True))
    process_emphasis(stack, nodes, bracket, _wrap)
    assert shape(nodes) == [("text", "[", []), ("emph", "", [("text", "a", [])])]
    assert list(stack) == [bracket]


def test_process_emphasis_never_pairs_across_a_bottom_bracket():
    stack = DelimiterStack()
    open_node = Inline(type="text", text="*")
    bracket_node = Inline(type="text", text="[")
    close_node = Inline(type="text", text="*")
    nodes = [open_node, bracket_node, close_node]
    stack.push(Delimiter("*", open_node, 1, 1, True, False))
    bracket = stack.push(Delimiter("[", bracket_node, 1, 1, False, False))
    stack.push(Delimiter("*", close_node, 1, 1, False, True))
    process_emphasis(stack, nodes, bracket, _wrap)
    assert shape(nodes) == [("text", "*", []), ("text", "[", []), ("text", "*", [])]
