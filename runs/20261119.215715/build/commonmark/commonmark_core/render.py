"""Serialize the block tree to HTML."""

from __future__ import annotations

from commonmark_core.blocks import Block, Document
from commonmark_core.inlines import parse_inlines, render_inlines
from commonmark_core.textutil import escape_html


def render_html(document: Document) -> str:
    """Serialize the top-level blocks of ``document`` to HTML, in document order."""
    return _render_children(document)


def _render_children(block: Block, tight: bool = False) -> str:
    return "".join(_render_block(child, tight) for child in block.children)


def _render_block(block: Block, tight: bool = False) -> str:
    if block.type == "block_quote":
        return f"<blockquote>\n{_render_children(block)}</blockquote>\n"
    if block.type == "list":
        return _render_list(block)
    if block.type == "list_item":
        return _render_list_item(block)
    if block.type == "paragraph":
        text = _render_inline_content(block)
        # A paragraph directly inside a tight list item is written as bare text; the list item
        # renderer adds the newline that separates it from a following block.
        return text if tight else f"<p>{text}</p>\n"
    if block.type == "heading":
        level = block.attrs["level"]
        return f"<h{level}>{_render_inline_content(block)}</h{level}>\n"
    if block.type == "thematic_break":
        return "<hr />\n"
    if block.type == "code_block":
        return _render_code_block(block)
    if block.type == "html_block":
        # HTML block content is emitted raw; its lines already carry their newlines.
        return block.raw_text or ""
    # Other block types are produced by later stories and render through their own branches.
    return ""


def _render_list(block: Block) -> str:
    if not block.attrs["ordered"]:
        open_tag = "<ul>"
    else:
        start = block.attrs["start"]
        open_tag = "<ol>" if start == 1 else f'<ol start="{start}">'
    closing = "ul" if not block.attrs["ordered"] else "ol"
    items = "".join(_render_list_item(item) for item in block.children)
    return f"{open_tag}\n{items}</{closing}>\n"


def _render_list_item(block: Block) -> str:
    tight = bool(block.parent.attrs.get("tight", True)) if block.parent is not None else False
    body = "<li>"
    for child in block.children:
        piece = _render_block(child, tight)
        if tight and child.type == "paragraph":
            # Tight paragraph text runs inline with the item's tag.
            body += piece
            continue
        # Any other block starts on its own line, as in the specification's examples.
        if not body.endswith("\n"):
            body += "\n"
        body += piece
    return f"{body}</li>\n"


def _render_inline_content(block: Block) -> str:
    """Parse the raw content of a paragraph or heading with the document's reference map."""
    return render_inlines(parse_inlines(block.raw_text or "", _refmap_of(block)))


def _refmap_of(block: Block) -> dict[str, tuple[str, str]]:
    """The reference map of the document that ``block`` belongs to; empty when it has none."""
    root = block
    while root.parent is not None:
        root = root.parent
    return getattr(root, "refmap", {})


def _render_code_block(block: Block) -> str:
    language = block.attrs.get("language")
    class_attr = f' class="language-{escape_html(language)}"' if language else ""
    return f"<pre><code{class_attr}>{escape_html(block.raw_text or '')}</code></pre>\n"
