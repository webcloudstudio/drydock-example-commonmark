"""List items: markers, start numbers, content indentation, blank-line starts and lazy continuation.

Each test acts on ``markdown_to_html`` or ``parse_blocks``, then reads the result back: the HTML
string, or the block tree (child types, parent links, open flags and attributes).
"""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def top_level_lists(lines):
    """Return the top-level list blocks of ``lines``, in document order."""
    return [child for child in parse_blocks(lines).children if child.type == "list"]


@pytest.mark.parametrize("marker", ["-", "+", "*"])
def test_bullet_markers_make_unordered_list(marker):
    assert markdown_to_html(f"{marker} a\n") == "<ul>\n<li>a</li>\n</ul>\n"


@pytest.mark.parametrize("marker", ["1.", "1)"])
def test_ordered_markers_make_ordered_list(marker):
    assert markdown_to_html(f"{marker} a\n") == "<ol>\n<li>a</li>\n</ol>\n"


@pytest.mark.parametrize(
    ("markdown", "expected"),
    [
        ("1. a\n", "<ol>\n<li>a</li>\n</ol>\n"),
        ("2. a\n", '<ol start="2">\n<li>a</li>\n</ol>\n'),
        ("0. a\n", '<ol start="0">\n<li>a</li>\n</ol>\n'),
        ("007. a\n", '<ol start="7">\n<li>a</li>\n</ol>\n'),
        ("123456789. a\n", '<ol start="123456789">\n<li>a</li>\n</ol>\n'),
    ],
)
def test_start_number_is_rendered_unless_it_is_one(markdown, expected):
    assert markdown_to_html(markdown) == expected


def test_ten_digit_number_is_not_a_list_marker():
    assert markdown_to_html("1234567890. a\n") == "<p>1234567890. a</p>\n"


@pytest.mark.parametrize("text", ["-one", "2.two", "-1. a"])
def test_marker_without_following_space_is_paragraph_text(text):
    assert markdown_to_html(f"{text}\n") == f"<p>{text}</p>\n"


@pytest.mark.parametrize("indent", [" ", "  ", "   "])
def test_marker_indented_up_to_three_spaces_is_a_list(indent):
    assert markdown_to_html(f"{indent}- a\n") == "<ul>\n<li>a</li>\n</ul>\n"


def test_marker_indented_four_spaces_is_indented_code():
    assert markdown_to_html("    - a\n") == "<pre><code>- a\n</code></pre>\n"


def test_same_bullet_character_joins_one_list():
    lists = top_level_lists(["- a", "- b"])
    assert len(lists) == 1
    assert [item.type for item in lists[0].children] == ["list_item", "list_item"]


def test_bullet_character_change_starts_new_list():
    assert markdown_to_html("- a\n+ b\n") == (
        "<ul>\n<li>a</li>\n</ul>\n<ul>\n<li>b</li>\n</ul>\n"
    )


def test_ordered_delimiter_change_starts_new_list():
    assert markdown_to_html("1. a\n1) b\n") == (
        "<ol>\n<li>a</li>\n</ol>\n<ol>\n<li>b</li>\n</ol>\n"
    )


def test_bullet_list_followed_by_ordered_item_starts_new_list():
    assert markdown_to_html("- a\n1. b\n") == (
        "<ul>\n<li>a</li>\n</ul>\n<ol>\n<li>b</li>\n</ol>\n"
    )


@pytest.mark.parametrize(
    "markdown",
    ["- a\n  - b\n", "- a\n   - b\n", "1. a\n   - b\n"],
    ids=["two-spaces", "three-spaces", "ordered-marker-width"],
)
def test_item_indented_to_content_column_takes_nested_list(markdown):
    lists = top_level_lists(markdown.splitlines())
    item = lists[0].children[0]
    assert [child.type for child in item.children] == ["paragraph", "list"]


def test_less_indented_item_is_sibling_not_nested():
    assert markdown_to_html("- a\n - b\n") == "<ul>\n<li>a</li>\n<li>b</li>\n</ul>\n"


def test_nested_list_renders_inside_tight_item():
    assert markdown_to_html("- a\n  - b\n") == (
        "<ul>\n<li>a\n<ul>\n<li>b</li>\n</ul>\n</li>\n</ul>\n"
    )


def test_two_spaces_too_few_for_ordered_item_gives_sibling_list():
    assert markdown_to_html("1. a\n  - b\n") == (
        "<ol>\n<li>a</li>\n</ol>\n<ul>\n<li>b</li>\n</ul>\n"
    )


def test_three_levels_of_nesting():
    assert markdown_to_html("- a\n  - b\n    - c\n") == (
        "<ul>\n<li>a\n<ul>\n<li>b\n<ul>\n<li>c</li>\n</ul>\n</li>\n</ul>\n</li>\n</ul>\n"
    )


def test_one_space_after_marker_sets_content_offset_to_two():
    assert markdown_to_html("- a\n  b\n") == "<ul>\n<li>a\nb</li>\n</ul>\n"


def test_four_spaces_after_marker_is_content_not_code():
    assert markdown_to_html("-    a\n") == "<ul>\n<li>a</li>\n</ul>\n"


def test_five_spaces_after_marker_begins_indented_code():
    assert markdown_to_html("-     code\n") == (
        "<ul>\n<li>\n<pre><code>code\n</code></pre>\n</li>\n</ul>\n"
    )


def test_tab_after_marker_sets_content_column():
    assert markdown_to_html("-\tfoo\n") == "<ul>\n<li>foo</li>\n</ul>\n"


@pytest.mark.parametrize("markdown", ["-\n  foo\n", "-   \n  foo\n"])
def test_item_starting_blank_takes_content_from_next_indented_line(markdown):
    assert markdown_to_html(markdown) == "<ul>\n<li>foo</li>\n</ul>\n"


@pytest.mark.parametrize("markdown", ["-\n\n  foo\n", "-\n\n\n  foo\n"])
def test_blank_line_after_blank_marker_ends_empty_item(markdown):
    assert markdown_to_html(markdown) == "<ul>\n<li></li>\n</ul>\n<p>foo</p>\n"


def test_empty_bullet_item_renders_empty_li():
    assert markdown_to_html("-\n") == "<ul>\n<li></li>\n</ul>\n"


def test_empty_ordered_item_renders_empty_li():
    assert markdown_to_html("1.\n") == "<ol>\n<li></li>\n</ol>\n"


def test_empty_item_between_two_items():
    assert markdown_to_html("- foo\n-\n- bar\n") == (
        "<ul>\n<li>foo</li>\n<li></li>\n<li>bar</li>\n</ul>\n"
    )


def test_blank_line_after_empty_item_keeps_list_open_for_next_item():
    # The blank line separates the empty item from the next one, so the list is loose (spec
    # example 317 has the same shape).
    assert markdown_to_html("-\n\n- b\n") == "<ul>\n<li></li>\n<li>\n<p>b</p>\n</li>\n</ul>\n"


def test_blank_line_after_empty_item_keeps_list_open_for_second_blank():
    assert markdown_to_html("-\n\n\n- b\n") == "<ul>\n<li></li>\n<li>\n<p>b</p>\n</li>\n</ul>\n"


def test_heading_after_blank_start_item_closes_the_list():
    assert markdown_to_html("-\n\n# h\n") == "<ul>\n<li></li>\n</ul>\n<h1>h</h1>\n"


def test_nested_list_may_start_on_line_after_blank_marker():
    assert markdown_to_html("-\n  - a\n") == (
        "<ul>\n<li>\n<ul>\n<li>a</li>\n</ul>\n</li>\n</ul>\n"
    )


def test_blank_line_between_paragraph_and_item_closes_the_list():
    assert markdown_to_html("- a\n\nb\n") == "<ul>\n<li>a</li>\n</ul>\n<p>b</p>\n"


def test_thematic_break_takes_precedence_over_list_item():
    assert markdown_to_html("* * *\n") == "<hr />\n"


def test_dash_space_dash_space_dash_is_thematic_break_not_item():
    assert markdown_to_html("- - -\n") == "<hr />\n"


def test_thematic_break_after_item_closes_the_list():
    assert markdown_to_html("- foo\n***\n") == (
        "<ul>\n<li>foo</li>\n</ul>\n<hr />\n"
    )


def test_bullet_item_interrupts_paragraph():
    assert markdown_to_html("foo\n- bar\n") == "<p>foo</p>\n<ul>\n<li>bar</li>\n</ul>\n"


def test_ordered_item_starting_at_one_interrupts_paragraph():
    assert markdown_to_html("foo\n1. bar\n") == "<p>foo</p>\n<ol>\n<li>bar</li>\n</ol>\n"


def test_ordered_item_not_starting_at_one_continues_paragraph():
    assert markdown_to_html("foo\n2. bar\n") == "<p>foo\n2. bar</p>\n"


def test_empty_item_does_not_interrupt_paragraph():
    assert markdown_to_html("foo\n*\n") == "<p>foo\n*</p>\n"


def test_empty_ordered_item_does_not_interrupt_paragraph():
    assert markdown_to_html("foo\n1.\n") == "<p>foo\n1.</p>\n"


def test_lazy_line_continues_item_paragraph():
    assert markdown_to_html("- foo\nbar\n") == "<ul>\n<li>foo\nbar</li>\n</ul>\n"


def test_lazy_line_continues_deepest_nested_paragraph():
    assert markdown_to_html("- a\n  - b\nc\n") == (
        "<ul>\n<li>a\n<ul>\n<li>b\nc</li>\n</ul>\n</li>\n</ul>\n"
    )


def test_lazy_line_continues_paragraph_inside_quote_and_list():
    assert markdown_to_html("> - a\nb\n") == (
        "<blockquote>\n<ul>\n<li>a\nb</li>\n</ul>\n</blockquote>\n"
    )


def test_lazy_line_does_not_extend_fenced_code_in_item():
    assert markdown_to_html("- ```\nfoo\n") == (
        "<ul>\n<li>\n<pre><code></code></pre>\n</li>\n</ul>\n<p>foo</p>\n"
    )


def test_item_with_heading_content():
    assert markdown_to_html("- # H\n") == "<ul>\n<li>\n<h1>H</h1>\n</li>\n</ul>\n"


def test_item_with_block_quote_content():
    assert markdown_to_html("- > a\n") == (
        "<ul>\n<li>\n<blockquote>\n<p>a</p>\n</blockquote>\n</li>\n</ul>\n"
    )


def test_item_with_fenced_code_content():
    assert markdown_to_html("1. ```\n   foo\n   ```\n") == (
        "<ol>\n<li>\n<pre><code>foo\n</code></pre>\n</li>\n</ol>\n"
    )


def test_fenced_code_after_paragraph_in_item_starts_on_new_line():
    assert markdown_to_html("- a\n  ```\n  b\n  ```\n") == (
        "<ul>\n<li>a\n<pre><code>b\n</code></pre>\n</li>\n</ul>\n"
    )


def test_quote_after_paragraph_in_item_closes_the_paragraph():
    assert markdown_to_html("- a\n  > b\n") == (
        "<ul>\n<li>a\n<blockquote>\n<p>b</p>\n</blockquote>\n</li>\n</ul>\n"
    )


def test_block_quote_containing_list_keeps_both_structures():
    assert markdown_to_html("> - a\n> - b\n") == (
        "<blockquote>\n<ul>\n<li>a</li>\n<li>b</li>\n</ul>\n</blockquote>\n"
    )


def test_list_item_block_tree_has_list_as_parent():
    lists = top_level_lists(["- a", "- b"])
    items = lists[0].children
    assert all(item.parent is lists[0] for item in items)
    assert lists[0].parent.type == "document"


def test_ordered_list_records_start_number():
    lists = top_level_lists(["3. a"])
    assert lists[0].attrs["ordered"] is True
    assert lists[0].attrs["start"] == 3


def test_bullet_list_has_no_start_number():
    lists = top_level_lists(["- a"])
    assert lists[0].attrs["ordered"] is False
    assert "start" not in lists[0].attrs


def test_list_and_items_are_closed_after_parsing():
    lists = top_level_lists(["- a", "- b"])
    assert lists[0].is_open is False
    assert [item.is_open for item in lists[0].children] == [False, False]


def test_list_closed_by_paragraph_has_document_parent():
    document = parse_blocks(["- a", "", "b"])
    assert [child.type for child in document.children] == ["list", "paragraph"]
    assert document.children[0].children[0].parent is document.children[0]


def test_dangling_list_is_closed_by_following_paragraph():
    document = parse_blocks(["-", "", "x"])
    assert [child.type for child in document.children] == ["list", "paragraph"]
    assert len(document.children[0].children) == 1


def test_empty_item_has_no_children():
    lists = top_level_lists(["-"])
    assert lists[0].children[0].children == []


def test_parsing_same_list_twice_gives_same_html():
    text = "- a\n  - b\nc\n- d\n"
    assert markdown_to_html(text) == markdown_to_html(text)


# The declared acceptance examples: the list-item examples of the supplied CommonMark 0.31.2
# specification, with the specification's HTML. Each is also checked by its acceptance check.
DECLARED_EXAMPLES = [
    (257, '- one\n\n two\n', '<ul>\n<li>one</li>\n</ul>\n<p>two</p>\n'),
    (259, ' -    one\n\n     two\n', '<ul>\n<li>one</li>\n</ul>\n<pre><code> two\n</code></pre>\n'),
    (262, '>>- one\n>>\n  >  > two\n', '<blockquote>\n<blockquote>\n<ul>\n<li>one</li>\n</ul>\n<p>two</p>\n</blockquote>\n</blockquote>\n'),
    (267, '123456789. ok\n', '<ol start="123456789">\n<li>ok</li>\n</ol>\n'),
    (269, '0. ok\n', '<ol start="0">\n<li>ok</li>\n</ol>\n'),
    (270, '003. ok\n', '<ol start="3">\n<li>ok</li>\n</ol>\n'),
    (278, '-    foo\n\n  bar\n', '<ul>\n<li>foo</li>\n</ul>\n<p>bar</p>\n'),
    (280, '-\n  foo\n-\n  ```\n  bar\n  ```\n-\n      baz\n', '<ul>\n<li>foo</li>\n<li>\n<pre><code>bar\n</code></pre>\n</li>\n<li>\n<pre><code>baz\n</code></pre>\n</li>\n</ul>\n'),
    (281, '-   \n  foo\n', '<ul>\n<li>foo</li>\n</ul>\n'),
    (282, '-\n\n  foo\n', '<ul>\n<li></li>\n</ul>\n<p>foo</p>\n'),
    (283, '- foo\n-\n- bar\n', '<ul>\n<li>foo</li>\n<li></li>\n<li>bar</li>\n</ul>\n'),
    (284, '- foo\n-   \n- bar\n', '<ul>\n<li>foo</li>\n<li></li>\n<li>bar</li>\n</ul>\n'),
    (285, '1. foo\n2.\n3. bar\n', '<ol>\n<li>foo</li>\n<li></li>\n<li>bar</li>\n</ol>\n'),
    (286, '*\n', '<ul>\n<li></li>\n</ul>\n'),
    (293, '  1.  A paragraph\n    with two lines.\n', '<ol>\n<li>A paragraph\nwith two lines.</li>\n</ol>\n'),
    (294, '> 1. > Blockquote\ncontinued here.\n', '<blockquote>\n<ol>\n<li>\n<blockquote>\n<p>Blockquote\ncontinued here.</p>\n</blockquote>\n</li>\n</ol>\n</blockquote>\n'),
    (295, '> 1. > Blockquote\n> continued here.\n', '<blockquote>\n<ol>\n<li>\n<blockquote>\n<p>Blockquote\ncontinued here.</p>\n</blockquote>\n</li>\n</ol>\n</blockquote>\n'),
    (296, '- foo\n  - bar\n    - baz\n      - boo\n', '<ul>\n<li>foo\n<ul>\n<li>bar\n<ul>\n<li>baz\n<ul>\n<li>boo</li>\n</ul>\n</li>\n</ul>\n</li>\n</ul>\n</li>\n</ul>\n'),
    (297, '- foo\n - bar\n  - baz\n   - boo\n', '<ul>\n<li>foo</li>\n<li>bar</li>\n<li>baz</li>\n<li>boo</li>\n</ul>\n'),
    (298, '10) foo\n    - bar\n', '<ol start="10">\n<li>foo\n<ul>\n<li>bar</li>\n</ul>\n</li>\n</ol>\n'),
    (299, '10) foo\n   - bar\n', '<ol start="10">\n<li>foo</li>\n</ol>\n<ul>\n<li>bar</li>\n</ul>\n'),
    (300, '- - foo\n', '<ul>\n<li>\n<ul>\n<li>foo</li>\n</ul>\n</li>\n</ul>\n'),
    (301, '1. - 2. foo\n', '<ol>\n<li>\n<ul>\n<li>\n<ol start="2">\n<li>foo</li>\n</ol>\n</li>\n</ul>\n</li>\n</ol>\n'),
]


@pytest.mark.parametrize(
    ("number", "markdown", "html"),
    DECLARED_EXAMPLES,
    ids=[f"example-{number}" for number, _, _ in DECLARED_EXAMPLES],
)
def test_declared_example_renders_specification_html(number, markdown, html):
    assert markdown_to_html(markdown) == html
