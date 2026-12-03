"""Fenced code blocks: fences, info strings, closing rules, indentation and rendering."""

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import parse_blocks


def only_block(lines):
    children = parse_blocks(lines).children
    assert len(children) == 1
    return children[0]


@pytest.mark.parametrize("fence", ["```", "~~~", "````", "~~~~~"])
def test_fence_renders_content_inside_pre_code(fence):
    assert markdown_to_html(f"{fence}\nfoo\n{fence}\n") == "<pre><code>foo\n</code></pre>\n"


def test_empty_fenced_block_renders_empty_code():
    assert markdown_to_html("```\n```\n") == "<pre><code></code></pre>\n"


def test_unclosed_fence_runs_to_end_of_document():
    assert markdown_to_html("```\nfoo\n\n  bar\n") == "<pre><code>foo\n\n  bar\n</code></pre>\n"


def test_unclosed_empty_fence_renders_empty_code():
    assert markdown_to_html("```\n") == "<pre><code></code></pre>\n"


def test_shorter_fence_inside_block_is_content():
    assert markdown_to_html("````\n```\nfoo\n````\n") == "<pre><code>```\nfoo\n</code></pre>\n"


def test_different_fence_character_does_not_close():
    assert markdown_to_html("```\naaa\n~~~\n```\n") == "<pre><code>aaa\n~~~\n</code></pre>\n"


def test_closing_fence_must_be_at_least_as_long():
    assert markdown_to_html("~~~~\naaa\n~~~\n~~~~\n") == "<pre><code>aaa\n~~~\n</code></pre>\n"


def test_closing_fence_may_be_longer_than_opening():
    assert markdown_to_html("```\naaa\n`````\n") == "<pre><code>aaa\n</code></pre>\n"


def test_closing_fence_may_have_trailing_spaces_and_tabs():
    assert markdown_to_html("```\naaa\n```  \t\n") == "<pre><code>aaa\n</code></pre>\n"


def test_closing_fence_with_info_string_is_content():
    assert markdown_to_html("```\naaa\n``` ruby\n```\n") == (
        "<pre><code>aaa\n``` ruby\n</code></pre>\n"
    )


def test_closing_fence_indented_four_spaces_is_content():
    assert markdown_to_html("```\naaa\n    ```\n```\n") == (
        "<pre><code>aaa\n    ```\n</code></pre>\n"
    )


def test_blank_lines_are_content_inside_fence():
    assert markdown_to_html("```\n\n  \n```\n") == "<pre><code>\n  \n</code></pre>\n"


def test_content_is_html_escaped_and_not_parsed():
    assert markdown_to_html("```\n<b>*x*</b>\n```\n") == (
        "<pre><code>&lt;b&gt;*x*&lt;/b&gt;\n</code></pre>\n"
    )


def test_language_class_from_first_info_word():
    assert markdown_to_html("```ruby startline=3\nfoo\n```\n") == (
        '<pre><code class="language-ruby">foo\n</code></pre>\n'
    )


def test_only_first_info_word_becomes_class():
    assert markdown_to_html("```  js  extra\nfoo\n```\n") == (
        '<pre><code class="language-js">foo\n</code></pre>\n'
    )


def test_info_string_backslash_escape_is_applied():
    assert markdown_to_html("``` foo\\+bar\nx\n```\n") == (
        '<pre><code class="language-foo+bar">x\n</code></pre>\n'
    )


def test_info_string_entity_is_decoded():
    assert markdown_to_html("``` f&ouml;&ouml;\nx\n```\n") == (
        '<pre><code class="language-föö">x\n</code></pre>\n'
    )


def test_class_value_is_html_escaped():
    assert markdown_to_html("``` a<b\nx\n```\n") == (
        '<pre><code class="language-a&lt;b">x\n</code></pre>\n'
    )


def test_backtick_fence_info_may_not_contain_backtick():
    # Not a fence, so the line is paragraph text (inline parsing is pass-through for now).
    block = only_block(["``` aa ```", "foo"])
    assert block.type == "paragraph"
    assert block.raw_text == "``` aa ```\nfoo"


def test_tilde_fence_info_may_contain_backticks():
    assert markdown_to_html("~~~ aa ``` ~~~\nfoo\n~~~\n") == (
        '<pre><code class="language-aa">foo\n</code></pre>\n'
    )


@pytest.mark.parametrize(("indent", "content", "expected"), [
    (" ", " aaa", "aaa"),
    ("  ", "  aaa", "aaa"),
    ("   ", "   aaa", "aaa"),
    ("  ", "aaa", "aaa"),
    (" ", "  aaa", " aaa"),
])
def test_fence_indentation_removed_from_content(indent, content, expected):
    block = only_block([f"{indent}```", content, "```"])
    assert block.raw_text == f"{expected}\n"


def test_content_without_fence_indentation_is_unchanged():
    assert only_block(["```", "  aaa", "```"]).raw_text == "  aaa\n"


def test_fence_interrupts_paragraph_without_blank_lines():
    assert markdown_to_html("foo\n```\nbar\n```\nbaz\n") == (
        "<p>foo</p>\n<pre><code>bar\n</code></pre>\n<p>baz</p>\n"
    )


def test_fence_of_four_spaces_is_indented_code_not_fence():
    block = only_block(["    ```", "    aaa"])
    assert block.type == "code_block"
    assert block.attrs["fenced"] is False


def test_closed_fence_block_has_is_open_false():
    assert only_block(["```", "a", "```"]).is_open is False


def test_fence_info_with_backtick_after_tildes_is_fine():
    assert only_block(["~~~ `x`", "a", "~~~"]).attrs["language"] == "`x`"
