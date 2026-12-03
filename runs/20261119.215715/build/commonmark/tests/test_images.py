"""Images: inline, full, collapsed and shortcut forms, alt text, escaping and bracket interactions."""

from commonmark_core import markdown_to_html
from commonmark_core.inlines import Inline, parse_inlines, render_inlines

REFMAP: dict[str, tuple[str, str]] = {"foo": ("/url", "title"), "bar": ("/bar", "")}


def html(markdown: str) -> str:
    return markdown_to_html(markdown)


def inline_html(text: str, refmap: dict[str, tuple[str, str]] | None = None) -> str:
    return render_inlines(parse_inlines(text, REFMAP if refmap is None else refmap))


def nodes(text: str, refmap: dict[str, tuple[str, str]] | None = None) -> list[Inline]:
    return parse_inlines(text, REFMAP if refmap is None else refmap)


# Inline images


def test_inline_image_with_title_renders_src_alt_and_title():
    assert html('![foo](/url "title")') == '<p><img src="/url" alt="foo" title="title" /></p>\n'


def test_inline_image_without_title_omits_title_attribute():
    assert html("![foo](/url)") == '<p><img src="/url" alt="foo" /></p>\n'


def test_image_with_empty_description_has_empty_alt():
    assert html("![](/url)") == '<p><img src="/url" alt="" /></p>\n'


def test_image_with_single_quoted_title_renders_title():
    assert html("![foo](/url 'title')") == '<p><img src="/url" alt="foo" title="title" /></p>\n'


def test_image_with_parenthesized_title_renders_title():
    assert html("![foo](/url (title))") == '<p><img src="/url" alt="foo" title="title" /></p>\n'


def test_image_destination_is_percent_encoded():
    assert html("![a](<a b>)") == '<p><img src="a%20b" alt="a" /></p>\n'


def test_bare_image_destination_with_space_and_no_title_is_literal():
    assert html("![a](/a b)") == "<p>![a](/a b)</p>\n"


def test_image_src_and_title_are_html_escaped():
    assert html('![a](/x&amp;y "say \\"hi\\"")') == (
        '<p><img src="/x&amp;y" alt="a" title="say &quot;hi&quot;" /></p>\n'
    )


def test_image_alt_is_html_escaped():
    assert html("![a < b](/u)") == '<p><img src="/u" alt="a &lt; b" /></p>\n'


# Alt text is the plain-string content


def test_alt_drops_emphasis_markers_and_keeps_text():
    assert html("![foo *bar*](/url)") == '<p><img src="/url" alt="foo bar" /></p>\n'


def test_alt_drops_strong_markers_and_keeps_text():
    assert html("![**foo**](/url)") == '<p><img src="/url" alt="foo" /></p>\n'


def test_alt_keeps_code_span_content():
    assert html("![a `b` c](/url)") == '<p><img src="/url" alt="a b c" /></p>\n'


def test_alt_flattens_link_to_its_text():
    assert html("![foo [bar](/url)](/u2)") == '<p><img src="/u2" alt="foo bar" /></p>\n'


def test_alt_flattens_nested_image_to_its_alt_text():
    assert html("![foo ![bar](/url)](/u2)") == '<p><img src="/u2" alt="foo bar" /></p>\n'


def test_alt_omits_raw_html_tags():
    assert html("![a <b>x</b>](/u)") == '<p><img src="/u" alt="a x" /></p>\n'


def test_alt_escapes_special_characters_once():
    assert html("![a &amp; b](/u)") == '<p><img src="/u" alt="a &amp; b" /></p>\n'


def test_alt_keeps_softbreak_as_newline():
    assert html("![a\nb](/u)") == '<p><img src="/u" alt="a\nb" /></p>\n'


# Reference forms


def test_full_reference_image_resolves_definition():
    assert html('![foo][ref]\n\n[ref]: /url "title"') == (
        '<p><img src="/url" alt="foo" title="title" /></p>\n'
    )


def test_full_reference_image_with_undefined_label_is_literal():
    assert html("![foo][nope]\n\n[foo]: /url") == "<p>![foo][nope]</p>\n"


def test_collapsed_reference_image_uses_its_description_as_label():
    assert html('![foo][]\n\n[foo]: /url "title"') == (
        '<p><img src="/url" alt="foo" title="title" /></p>\n'
    )


def test_shortcut_reference_image_uses_bare_description_as_label():
    assert html('![foo]\n\n[foo]: /url "title"') == (
        '<p><img src="/url" alt="foo" title="title" /></p>\n'
    )


def test_shortcut_reference_image_alt_comes_from_description_with_emphasis():
    assert html("![foo *bar*]\n\n[foo *bar*]: train.jpg") == (
        '<p><img src="train.jpg" alt="foo bar" /></p>\n'
    )


def test_undefined_shortcut_reference_image_is_literal_text():
    assert html("![nope]\n\n[foo]: /url") == "<p>![nope]</p>\n"


def test_reference_image_definition_without_title_omits_title():
    assert html("![foo][ref]\n\n[ref]: /url") == '<p><img src="/url" alt="foo" /></p>\n'


# Literal exclamation marks and escapes


def test_bang_not_followed_by_bracket_is_literal():
    assert inline_html("wow!") == "wow!"


def test_bang_at_end_of_text_is_literal():
    assert inline_html("!") == "!"


def test_escaped_bang_before_ordinary_reference_link_leaves_literal_bang():
    assert html("\\![foo]\n\n[foo]: /url") == '<p>!<a href="/url">foo</a></p>\n'


def test_escaped_bracket_after_bang_is_literal_text():
    assert html("!\\[foo](/url)") == "<p>![foo](/url)</p>\n"


def test_unclosed_image_opener_is_literal_text():
    assert html("![foo") == "<p>![foo</p>\n"


def test_image_parse_produces_an_image_node():
    result = nodes("![a](/u)")
    assert [node.type for node in result] == ["image"]
    assert result[0].attrs["destination"] == "/u"
    assert result[0].attrs["alt"] == "a"


# Bracket interactions


def test_image_inside_link_keeps_the_link():
    assert html("[![moon](moon.jpg)](/uri)") == (
        '<p><a href="/uri"><img src="moon.jpg" alt="moon" /></a></p>\n'
    )


def test_link_inside_image_description_is_allowed_and_flattened():
    assert html("![[foo](uri1)](uri2)") == '<p><img src="uri2" alt="foo" /></p>\n'


def test_image_does_not_deactivate_an_earlier_link_opener():
    assert html("[foo ![bar](/img)](/uri)") == (
        '<p><a href="/uri">foo <img src="/img" alt="bar" /></a></p>\n'
    )


def test_link_inside_link_is_still_not_nested():
    assert html("[foo [bar](/uri)](/uri2)") == '<p>[foo <a href="/uri">bar</a>](/uri2)</p>\n'


def test_image_inside_image_description_renders_outer_image_with_flat_alt():
    assert html("![a ![b](/inner)](/outer)") == '<p><img src="/outer" alt="a b" /></p>\n'


def test_emphasis_inside_image_description_is_applied_then_flattened():
    assert inline_html("![*a*](/u)") == '<img src="/u" alt="a" />'


def test_image_closes_on_first_matching_bracket_pair():
    assert html("![a](/u) and ![b](/v)") == (
        '<p><img src="/u" alt="a" /> and <img src="/v" alt="b" /></p>\n'
    )


# Idempotence and boundaries


def test_rendering_the_same_image_twice_gives_the_same_html():
    assert html("![foo](/url)") == html("![foo](/url)")


def test_image_only_inside_paragraph_text_keeps_surrounding_text():
    assert html("a ![b](/c) d") == '<p>a <img src="/c" alt="b" /> d</p>\n'
