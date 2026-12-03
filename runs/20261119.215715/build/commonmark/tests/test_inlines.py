"""Inline scanner: text nodes, escapes, entities, soft breaks, handler registry and precedence."""

import pytest
from html.entities import html5

from commonmark_core import inlines, markdown_to_html
from commonmark_core.inlines import Inline, parse_inlines, register_handler, render_inlines

REFMAP: dict[str, tuple[str, str]] = {}


def texts(nodes):
    """Compact view of nodes as (type, text) pairs for read-back comparison."""
    return [(node.type, node.text) for node in nodes]


def parse(text):
    return texts(parse_inlines(text, REFMAP))


@pytest.fixture
def clean_handlers(monkeypatch):
    """Give a test its own copy of the handler registry; the real one is restored afterwards."""
    monkeypatch.setattr(inlines, "_handlers", dict(inlines._handlers))


# Parsing: empty, text runs and soft breaks


def test_empty_subject_yields_no_nodes():
    assert parse_inlines("", REFMAP) == []


def test_plain_text_is_one_text_node():
    assert parse("hello") == [("text", "hello")]


def test_non_trigger_punctuation_is_text():
    assert parse("hello $.;'there") == [("text", "hello $.;'there")]


def test_non_ascii_text_is_preserved():
    assert parse("Foo χρῆν") == [("text", "Foo χρῆν")]


def test_internal_spaces_are_preserved():
    assert parse("Multiple     spaces") == [("text", "Multiple     spaces")]


def test_line_ending_becomes_softbreak_between_text_nodes():
    assert parse("foo\nbaz") == [("text", "foo"), ("softbreak", "\n"), ("text", "baz")]


def test_one_space_before_line_ending_is_removed_as_soft_break():
    assert parse("foo \nbaz") == [("text", "foo"), ("softbreak", "\n"), ("text", "baz")]


def test_three_spaces_before_line_ending_make_a_hard_break():
    # Two or more spaces before a line ending form a hard break (spec example 638).
    assert parse("foo   \nbaz") == [("text", "foo"), ("hard_break", ""), ("text", "baz")]


def test_tab_before_line_ending_is_removed():
    assert parse("foo\t\nbaz") == [("text", "foo"), ("softbreak", "\n"), ("text", "baz")]


def test_leading_spaces_after_line_ending_are_removed():
    assert parse("foo \n baz") == [("text", "foo"), ("softbreak", "\n"), ("text", "baz")]


def test_leading_tab_after_line_ending_is_removed():
    assert parse("foo\n\tbaz") == [("text", "foo"), ("softbreak", "\n"), ("text", "baz")]


def test_consecutive_line_endings_each_produce_a_softbreak():
    assert parse("a\n\nb") == [("text", "a"), ("softbreak", "\n"), ("softbreak", "\n"), ("text", "b")]


def test_text_nodes_merge_across_non_trigger_scans():
    assert parse("a\\*b") == [("text", "a*b")]


def test_parse_inlines_does_not_change_the_refmap():
    refmap = {"foo": ("/url", "")}
    parse_inlines("[foo]", refmap)
    assert refmap == {"foo": ("/url", "")}


# Backslash escapes


@pytest.mark.parametrize("char", list("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"))
def test_backslash_before_ascii_punctuation_yields_that_character(char):
    assert parse("\\" + char) == [("text", char)]


def test_escaped_backslash_yields_one_backslash():
    assert parse("\\\\") == [("text", "\\")]


def test_escaped_backslash_does_not_escape_the_next_character():
    assert parse("\\\\*") == [("text", "\\*")]


def test_backslash_before_letter_stays_literal():
    assert parse("\\a") == [("text", "\\a")]


def test_backslash_before_space_stays_literal():
    assert parse("\\ x") == [("text", "\\ x")]


def test_trailing_backslash_stays_literal():
    assert parse("a\\") == [("text", "a\\")]


def test_escaped_ampersand_is_not_decoded_as_entity():
    assert parse("\\&amp;") == [("text", "&amp;")]


# Entity and numeric references


def test_named_entity_decodes_to_character():
    assert parse("&amp;") == [("text", "&")]


def test_named_entity_with_multiple_code_points_decodes():
    assert parse("&ngE;") == [("text", html5["ngE;"])]


def test_decimal_numeric_reference_decodes():
    assert parse("&#35;") == [("text", "#")]


def test_hex_numeric_reference_decodes():
    assert parse("&#X22;") == [("text", '"')]


def test_zero_numeric_reference_becomes_replacement_character():
    assert parse("&#0;") == [("text", "\ufffd")]


def test_unknown_named_entity_stays_literal():
    assert parse("&nosuch;") == [("text", "&nosuch;")]


def test_bare_ampersand_stays_literal():
    assert parse("a & b") == [("text", "a & b")]


def test_entity_without_semicolon_stays_literal():
    assert parse("&amp") == [("text", "&amp")]


# Triggers without a registered handler are literal text


@pytest.mark.parametrize("char", list("`<*_[]!"))
def test_unregistered_trigger_is_emitted_as_literal_text(char, clean_handlers):
    for trigger in "`<*_[]!":
        inlines._handlers.pop(trigger, None)
    assert parse("a" + char + "b") == [("text", "a" + char + "b")]


# Handler registry


def test_registered_handler_is_dispatched_at_its_trigger(clean_handlers):
    def star(parser):
        parser.add_node(Inline(type="emph", text="x"))
        parser.pos += 1
        return True

    register_handler("*", star)
    assert parse("a*b") == [("text", "a"), ("emph", "x"), ("text", "b")]


def test_handler_returning_false_leaves_trigger_as_literal(clean_handlers):
    register_handler("*", lambda parser: False)
    assert parse("a*b") == [("text", "a*b")]


def test_registering_a_handler_for_a_non_trigger_is_rejected(clean_handlers):
    with pytest.raises(ValueError):
        register_handler("x", lambda parser: True)


def test_registering_a_multi_character_string_is_rejected(clean_handlers):
    with pytest.raises(ValueError):
        register_handler("**", lambda parser: True)


def test_handler_that_consumes_no_input_is_reported(clean_handlers):
    register_handler("*", lambda parser: True)
    with pytest.raises(RuntimeError):
        parse_inlines("*", REFMAP)


def test_handler_receives_the_reference_map(clean_handlers):
    seen = {}

    def capture(parser):
        seen["refmap"] = parser.refmap
        parser.pos += 1
        return True

    register_handler("[", capture)
    refmap = {"label": ("/u", "")}
    parse_inlines("[", refmap)
    assert seen["refmap"] is refmap


# Rendering


def test_render_empty_list_is_empty_string():
    assert render_inlines([]) == ""


def test_render_text_escapes_html_specials():
    assert render_inlines([Inline(type="text", text='<a> & "b"')]) == "&lt;a&gt; &amp; &quot;b&quot;"


def test_render_softbreak_is_newline():
    assert render_inlines([Inline(type="softbreak", text="\n")]) == "\n"


def test_render_decoded_entity_is_escaped_again():
    assert render_inlines(parse_inlines("&lt;", REFMAP)) == "&lt;"


def test_render_is_idempotent_on_same_nodes():
    nodes = parse_inlines("a\nb", REFMAP)
    assert render_inlines(nodes) == render_inlines(nodes)


# Through the whole pipeline: paragraphs and headings


def test_paragraph_soft_break_renders_as_newline():
    assert markdown_to_html("foo\nbaz\n") == "<p>foo\nbaz</p>\n"


def test_paragraph_trailing_spaces_before_soft_break_are_removed():
    assert markdown_to_html("foo \n baz\n") == "<p>foo\nbaz</p>\n"


def test_paragraph_entity_is_decoded_then_escaped_once():
    assert markdown_to_html("&amp; &lt;\n") == "<p>&amp; &lt;</p>\n"


def test_paragraph_named_entity_renders_as_character():
    assert markdown_to_html("&copy;\n") == "<p>©</p>\n"


def test_heading_content_is_inline_parsed():
    assert markdown_to_html("# a &amp; b\n") == "<h1>a &amp; b</h1>\n"


def test_heading_backslash_escape_is_resolved():
    assert markdown_to_html("# a\\*b\n") == "<h1>a*b</h1>\n"


def test_setext_heading_keeps_its_soft_break():
    assert markdown_to_html("foo\nbar\n===\n") == "<h1>foo\nbar</h1>\n"


def test_block_structure_takes_precedence_over_inline_text():
    # A line that is a block start is a block, even though its text would parse inline.
    assert markdown_to_html("# \\*x\n") == "<h1>*x</h1>\n"


def test_escaped_block_marker_is_paragraph_text():
    assert markdown_to_html("\\# not a heading\n") == "<p># not a heading</p>\n"


def test_escaped_list_marker_is_paragraph_text():
    assert markdown_to_html("1\\. not a list\n") == "<p>1. not a list</p>\n"


def test_paragraph_inside_block_quote_is_inline_parsed():
    assert markdown_to_html("> a &amp; b\n") == "<blockquote>\n<p>a &amp; b</p>\n</blockquote>\n"


def test_paragraph_inside_list_item_is_inline_parsed():
    assert markdown_to_html("- a\\*b\n") == "<ul>\n<li>a*b</li>\n</ul>\n"
