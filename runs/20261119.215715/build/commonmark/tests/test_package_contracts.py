"""Module contracts: every package module imports cleanly and exposes its documented entry point."""

import importlib

import pytest

from commonmark_core import markdown_to_html
from commonmark_core.blocks import Block, Document, parse_blocks
from commonmark_core.inlines import Inline, parse_inlines
from commonmark_core.preprocess import normalize_input, split_lines
from commonmark_core.render import render_html
from commonmark_core.textutil import encode_url, escape_html

MODULE_FUNCTIONS = {
    "preprocess": ["normalize_input", "split_lines"],
    "blocks": ["parse_blocks"],
    "inlines": ["parse_inlines"],
    "render": ["render_html"],
    "textutil": ["escape_html", "encode_url"],
}


@pytest.mark.parametrize(
    ("module_name", "function_name"),
    [(m, f) for m, funcs in MODULE_FUNCTIONS.items() for f in funcs],
)
def test_module_exposes_documented_entry_function(module_name, function_name):
    module = importlib.import_module("commonmark_core." + module_name)
    assert callable(getattr(module, function_name))


def test_package_exposes_markdown_to_html():
    package = importlib.import_module("commonmark_core")
    assert callable(package.markdown_to_html)


def test_empty_input_converts_to_empty_output():
    assert markdown_to_html("") == ""


def test_block_contract_defaults():
    block = Block(type="paragraph")
    assert block.children == []
    assert block.parent is None
    assert block.is_open is True
    assert block.raw_text is None
    assert block.attrs == {}


def test_document_is_root_block_with_empty_refmap():
    document = parse_blocks([])
    assert isinstance(document, Document)
    assert document.type == "document"
    assert document.refmap == {}
    assert document.children == []


def test_parse_blocks_pass_through_returns_document_for_nonempty_lines():
    document = parse_blocks(["text"])
    assert isinstance(document, Document)
    assert document.type == "document"


def test_parse_inlines_returns_text_node_for_plain_text():
    nodes = parse_inlines("text", {})
    assert [(node.type, node.text) for node in nodes] == [("text", "text")]


def test_inline_contract_defaults():
    node = Inline(type="text")
    assert node.text == ""
    assert node.children == []
    assert node.attrs == {}


def test_render_html_of_empty_document_is_empty():
    assert render_html(Document()) == ""


def test_pipeline_matches_stage_functions():
    text = "a\r\nb\x00c"
    lines = split_lines(normalize_input(text))
    assert markdown_to_html(text) == render_html(parse_blocks(lines))


def test_textutil_functions_are_used_through_public_import():
    assert escape_html("<") == "&lt;"
    assert encode_url(" ") == "%20"
