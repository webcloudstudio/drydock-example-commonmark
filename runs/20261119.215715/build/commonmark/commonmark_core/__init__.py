"""CommonMark 0.31.2 parser package.

Public entry point: :func:`markdown_to_html`, which converts a Markdown string to HTML.
Processing follows the specification appendix in two phases: block structure first
(``blocks``), then inline parsing (``inlines``), followed by serialization (``render``).
"""

from __future__ import annotations

from commonmark_core.blocks import parse_blocks
from commonmark_core.preprocess import normalize_input, split_lines
from commonmark_core.render import render_html

__all__ = ["markdown_to_html"]


def markdown_to_html(text: str) -> str:
    """Convert a Markdown document (already decoded text) to an HTML string."""
    lines = split_lines(normalize_input(text))
    document = parse_blocks(lines)
    return render_html(document)
