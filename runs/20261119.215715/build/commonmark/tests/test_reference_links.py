"""Reference links: full, collapsed and shortcut forms resolved against the link reference map."""

from commonmark_core import markdown_to_html
from commonmark_core.inlines import Inline, parse_inlines

REFMAP: dict[str, tuple[str, str]] = {"foo": ("/url", "title"), "bar": ("/bar", "")}


def html(markdown: str) -> str:
    return markdown_to_html(markdown)


def nodes(text: str, refmap: dict[str, tuple[str, str]] | None = None) -> list[Inline]:
    return parse_inlines(text, REFMAP if refmap is None else refmap)


# Full reference: [text][label]


def test_full_reference_resolves_definition_destination_and_title():
    assert html('[foo][ref]\n\n[ref]: /url "title"') == '<p><a href="/url" title="title">foo</a></p>\n'


def test_full_reference_without_title_has_no_title_attribute():
    assert html("[foo][ref]\n\n[ref]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_full_reference_with_undefined_label_is_literal():
    assert html("[foo][nope]\n\n[foo]: /url") == "<p>[foo][nope]</p>\n"


def test_full_reference_label_matching_ignores_case():
    assert html("[foo][REF]\n\n[ref]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_full_reference_label_collapses_internal_whitespace():
    assert html("[foo][a   b]\n\n[a b]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_full_reference_label_trims_leading_and_trailing_whitespace():
    assert html("[foo][ a ]\n\n[a]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_space_between_text_and_label_prevents_full_reference():
    # "[foo]" is not a link (undefined); "[ref]" on its own is a shortcut link.
    assert html("[foo] [ref]\n\n[ref]: /url") == '<p>[foo] <a href="/url">ref</a></p>\n'


def test_line_ending_between_text_and_label_prevents_full_reference():
    assert html("[foo]\n[ref]\n\n[ref]: /url") == '<p>[foo]\n<a href="/url">ref</a></p>\n'


def test_full_reference_text_keeps_emphasis():
    assert html("[*foo*][ref]\n\n[ref]: /url") == '<p><a href="/url"><em>foo</em></a></p>\n'


def test_full_reference_text_may_contain_spaces():
    assert html("[foo bar][ref]\n\n[ref]: /url") == '<p><a href="/url">foo bar</a></p>\n'


def test_full_reference_label_with_whitespace_only_is_not_a_label():
    assert html("[foo][ ]") == "<p>[foo][ ]</p>\n"


# Collapsed reference: [text][]


def test_collapsed_reference_uses_link_text_as_label():
    assert html("[foo][]\n\n[foo]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_collapsed_reference_with_undefined_label_is_literal():
    assert html("[foo][]\n\n[bar]: /url") == "<p>[foo][]</p>\n"


def test_collapsed_reference_label_matching_ignores_case():
    assert html("[Foo][]\n\n[foo]: /url") == '<p><a href="/url">Foo</a></p>\n'


def test_collapsed_reference_text_with_invalid_label_is_literal():
    # Whitespace-only text cannot be a label, so "[ ][]" is not a collapsed reference.
    assert html("[ ][]") == "<p>[ ][]</p>\n"


# Shortcut reference: [text]


def test_shortcut_reference_resolves_from_bracketed_text():
    assert html("[foo]\n\n[foo]: /url") == '<p><a href="/url">foo</a></p>\n'


def test_shortcut_reference_with_undefined_label_is_literal():
    assert html("[foo]\n\n[bar]: /url") == "<p>[foo]</p>\n"


def test_shortcut_reference_label_matching_ignores_case():
    assert html("[FOO]\n\n[foo]: /url") == '<p><a href="/url">FOO</a></p>\n'


def test_shortcut_reference_keeps_title_from_definition():
    assert html('[foo]\n\n[foo]: /url "t"') == '<p><a href="/url" title="t">foo</a></p>\n'


def test_shortcut_reference_label_is_raw_text_including_emphasis_markers():
    # Matching uses the raw label text, so "*foo*" does not match a definition "foo".
    assert html("[*foo*]\n\n[foo]: /url") == "<p>[<em>foo</em>]</p>\n"
    assert html("[*foo*]\n\n[*foo*]: /url") == '<p><a href="/url"><em>foo</em></a></p>\n'


def test_shortcut_reference_is_used_when_next_bracket_has_no_valid_label():
    assert html("[foo][ ]\n\n[foo]: /url") == '<p><a href="/url">foo</a>[ ]</p>\n'


# Precedence and nesting


def test_inline_link_takes_precedence_over_reference():
    assert html("[foo](/inline)\n\n[foo]: /url") == '<p><a href="/inline">foo</a></p>\n'


def test_failed_inline_form_falls_back_to_shortcut_reference():
    assert html("[foo](not a link)\n\n[foo]: /url") == '<p><a href="/url">foo</a>(not a link)</p>\n'


def test_full_reference_label_is_used_rather_than_text_when_both_are_defined():
    assert html("[foo][bar]\n\n[foo]: /url\n[bar]: /bar") == '<p><a href="/bar">foo</a></p>\n'


def test_reference_link_inside_reference_link_text_is_not_nested():
    assert html("[foo [bar]][foo]\n\n[bar]: /bar\n[foo]: /url") == (
        '<p>[foo <a href="/bar">bar</a>]<a href="/url">foo</a></p>\n'
    )


# Definitions: normalization and first-wins


def test_first_definition_for_a_label_wins():
    assert html("[foo]\n\n[foo]: /first\n[foo]: /second") == '<p><a href="/first">foo</a></p>\n'


def test_definition_destination_is_percent_encoded_in_href():
    assert html("[foo]\n\n[foo]: <my url>") == '<p><a href="my%20url">foo</a></p>\n'


def test_label_of_maximum_length_is_a_valid_reference():
    label = "a" * 999
    assert html(f"[{label}]\n\n[{label}]: /url") == f'<p><a href="/url">{label}</a></p>\n'


def test_label_over_maximum_length_is_not_a_reference():
    # Too long to be a definition, so the second line is an ordinary paragraph.
    label = "a" * 1000
    assert html(f"[{label}]\n\n[{label}]: /url") == f"<p>[{label}]</p>\n<p>[{label}]: /url</p>\n"


# Node structure (inline level, via parse_inlines)


def test_full_reference_produces_one_link_node_with_definition_attributes():
    result = nodes("[foo][x]", {"x": ("/url", "t")})
    assert len(result) == 1
    assert result[0].type == "link"
    assert result[0].attrs == {"destination": "/url", "title": "t"}
    assert [child.text for child in result[0].children] == ["foo"]


def test_reference_without_title_stores_none_title():
    result = nodes("[foo]", {"foo": ("/url", "")})
    assert result[0].attrs["title"] is None


def test_undefined_reference_leaves_text_nodes_only():
    result = nodes("[foo][bar]", {"baz": ("/baz", "")})
    assert all(node.type == "text" for node in result)
