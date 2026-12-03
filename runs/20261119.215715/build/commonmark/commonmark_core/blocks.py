"""Phase 1: block structure and link reference map.

Lines are processed sequentially against a stack of open containers. Each line goes through these
steps, in order: continuation of an open multi-line leaf (fenced code, HTML block, indented code)
when every open container matched, container continuation matching (block quotes and list items),
new container and block starts, then remaining text. Block starts are the hook tuple
``_BLOCK_STARTS``; each start is a pure probe that returns an action when it applies, so the parser
closes unmatched containers only once a start or non-lazy content is known. List items are not in
the hook tuple: they can reuse the open list, which the generic interrupt would close. A start that
can interrupt a paragraph closes it first. Paragraph closing extracts link reference definitions
into the document's reference map.

Lists sit on the container stack directly above their items. A list counts as matched whenever it
is reached, so the matched depth includes it; a list with no matched item is "dangling" and is
closed by the next line that is not a blank line or a new item of the same type.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from commonmark_core.linkparse import (
    normalize_label,
    parse_reference_definitions,
    process_text,
)

_WHITESPACE = " \t"
_INDENT_COLUMNS = 4


@dataclass(eq=False)
class Block:
    """A node in the block tree.

    ``type`` is one of ``document``, ``paragraph``, ``heading``, ``thematic_break``,
    ``block_quote``, ``list``, ``list_item``, ``code_block`` or ``html_block``.
    ``attrs`` carries type-specific attributes (for example heading ``level``). A ``list`` holds
    ``ordered``, ``delimiter``, ``start`` (ordered lists only) and ``tight``. A ``list_item`` holds
    ``indent``, the content offset in columns, and ``blank_start``, true when the marker line is
    blank.
    ``raw_text`` holds literal content: paragraph text, heading content, or for code and HTML
    blocks the content lines, each followed by a newline.
    """

    type: str
    children: list[Block] = field(default_factory=list)
    parent: Block | None = None
    is_open: bool = True
    raw_text: str | None = None
    attrs: dict[str, Any] = field(default_factory=dict)


@dataclass(eq=False)
class Document(Block):
    """The root block; additionally holds the link reference map collected in phase 1."""

    type: str = "document"
    refmap: dict[str, tuple[str, str]] = field(default_factory=dict)


# Hook points. Each entry is called with (parser, line, column), where ``column`` is the absolute
# column where ``line`` starts, and returns an action (a no-argument callable that applies the
# block start) when the line starts that block, otherwise None. The probe must not change the
# parser. Defined below the parser class, where they can refer to it.
Action = Callable[[], None]
BlockStart = Callable[["_Parser", str, int], "Action | None"]


def parse_blocks(lines: list[str]) -> Document:
    """Build the block tree for ``lines`` and return the closed document."""
    parser = _Parser()
    for line in lines:
        parser.feed(line)
    return parser.finish()


def is_thematic_break(line: str, base: int = 0) -> bool:
    """True when ``line`` is a thematic break: three or more matching ``-``, ``_`` or ``*``.

    ``base`` is the absolute column where ``line`` starts, so that a tab's width is measured from
    the right tab stop.
    """
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return False
    return _THEMATIC_BREAK.fullmatch(line.lstrip(_WHITESPACE)) is not None


def parse_atx_heading(line: str, base: int = 0) -> tuple[int, str] | None:
    """Return ``(level, content)`` when ``line`` is an ATX heading, otherwise None."""
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return None
    body = line.lstrip(_WHITESPACE)
    level = len(body) - len(body.lstrip("#"))
    if not 1 <= level <= 6:
        return None
    rest = body[level:]
    if rest and rest[0] not in _WHITESPACE:
        return None
    return level, _heading_content(rest)


def _heading_content(rest: str) -> str:
    """Strip the optional closing sequence and surrounding spaces and tabs from heading text."""
    text = rest.rstrip(_WHITESPACE)
    end = len(text)
    start = end
    while start > 0 and text[start - 1] == "#":
        start -= 1
    # A closing run counts only when it is the whole content or follows a space or tab; an
    # escaped or glued "#" is content.
    if start < end and (start == 0 or text[start - 1] in _WHITESPACE):
        return text[:start].strip(_WHITESPACE)
    return text.strip(_WHITESPACE)


def _setext_level(line: str, base: int = 0) -> int | None:
    """Return 1 or 2 when ``line`` is a setext underline (``=`` or ``-`` run), otherwise None.

    Up to three columns of indentation are allowed, then the run, then only trailing spaces or
    tabs. Internal spaces make the line something else.
    """
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return None
    match = _SETEXT_UNDERLINE.fullmatch(line.lstrip(_WHITESPACE))
    if match is None:
        return None
    return 1 if match.group(1)[0] == "=" else 2


def _is_blank(line: str) -> bool:
    return line.strip(_WHITESPACE) == ""


# Column arithmetic. Every helper takes ``base``, the absolute column where ``line`` starts, and
# returns or measures columns relative to that start. A tab advances to the next multiple of four
# in absolute columns, so its width depends on ``base`` once a container has consumed a partial
# tab. Callers track the absolute column of each remainder string and pass it along.


def _indent_columns(line: str, base: int = 0) -> int:
    """Width of the leading spaces and tabs of ``line``, in columns from its start at ``base``."""
    column = base
    for char in line:
        if char == " ":
            column += 1
        elif char == "\t":
            column = (column // 4 + 1) * 4
        else:
            break
    return column - base


def _remove_columns(line: str, count: int, base: int = 0) -> str:
    """Remove up to ``count`` columns of leading whitespace, starting at absolute column ``base``.

    A tab that straddles the boundary is replaced by the spaces that remain after the boundary.
    The tabs that follow keep their own widths, because the caller advances ``base`` by the
    columns it removed.
    """
    column = base
    target = base + count
    index = 0
    while index < len(line) and column < target:
        char = line[index]
        if char == " ":
            column += 1
        elif char == "\t":
            next_column = (column // 4 + 1) * 4
            if next_column > target:
                return " " * (next_column - target) + line[index + 1 :]
            column = next_column
        else:
            break
        index += 1
    return line[index:]


def _quote_marker(line: str, base: int = 0) -> tuple[str, int] | None:
    """Return ``(rest, column)`` after a block quote marker, or None when ``line`` has no marker.

    A marker is up to three columns of indentation, ``>``, and one optional space. A tab after
    ``>`` is counted as columns to the next 4-column stop: one column is consumed as the optional
    space and the rest of the tab stays as spaces of indentation. ``column`` is the absolute
    column where ``rest`` starts.
    """
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return None
    body = line.lstrip(_WHITESPACE)
    if not body.startswith(">"):
        return None
    marker_column = base + _indent_columns(line, base)
    after_marker = marker_column + 1
    after = body[1:]
    if after.startswith(" "):
        return after[1:], after_marker + 1
    if after.startswith("\t"):
        width = (after_marker // 4 + 1) * 4 - after_marker
        return " " * (width - 1) + after[1:], after_marker + 1
    return after, after_marker


_THEMATIC_BREAK = re.compile(r" {0,3}([-_*])(?:[ \t]*\1){2,}[ \t]*")
_SETEXT_UNDERLINE = re.compile(r"(=+|-+)[ \t]*")

_FENCE_OPEN = re.compile(r"(`{3,}|~{3,})(.*)")
_FENCE_CLOSE = re.compile(r"(`{3,}|~{3,})[ \t]*")

_KIND6_TAGS = (
    "address", "article", "aside", "base", "basefont", "blockquote", "body", "caption",
    "center", "col", "colgroup", "dd", "details", "dialog", "dir", "div", "dl", "dt",
    "fieldset", "figcaption", "figure", "footer", "form", "frame", "frameset", "h1", "h2",
    "h3", "h4", "h5", "h6", "head", "header", "hr", "html", "iframe", "legend", "li", "link",
    "main", "menu", "menuitem", "nav", "noframes", "ol", "optgroup", "option", "p", "param",
    "search", "section", "summary", "table", "tbody", "td", "tfoot", "th", "thead", "title",
    "tr", "track", "ul",
)
_RAW_TEXT_NAMES = frozenset({"pre", "script", "style", "textarea"})
_HTML_KIND1 = re.compile(r"<(?:pre|script|style|textarea)(?=[ \t>]|$)", re.IGNORECASE)
_HTML_KIND4 = re.compile(r"<![A-Za-z]")
_HTML_KIND6 = re.compile(
    r"</?(?:" + "|".join(_KIND6_TAGS) + r")(?=[ \t]|/?>|$)", re.IGNORECASE
)
_HTML_END1 = re.compile(r"</(?:pre|script|style|textarea)>", re.IGNORECASE)
_ATTR_NAME = r"[A-Za-z_:][A-Za-z0-9_.:-]*"
_ATTR_VALUE = '[^ \\t"\'=<>`]+|\'[^\']*\'|"[^"]*"'
_ATTRIBUTE = r"[ \t]+" + _ATTR_NAME + r"(?:[ \t]*=[ \t]*(?:" + _ATTR_VALUE + r"))?"
_OPEN_TAG = r"<([A-Za-z][A-Za-z0-9-]*)(?:" + _ATTRIBUTE + r")*[ \t]*/?>"
_CLOSE_TAG = r"</([A-Za-z][A-Za-z0-9-]*)[ \t]*>"
_HTML_KIND7 = re.compile("(?:" + _OPEN_TAG + "|" + _CLOSE_TAG + r")[ \t]*")

# A list marker: one to nine ASCII digits followed by "." or ")". Bullets are "-", "+" or "*".
_ORDERED_MARKER = re.compile(r"([0-9]{1,9})([.)])")


@dataclass(frozen=True)
class _ListMarker:
    """A list item marker found at the start of a line, with its content offset.

    ``indent`` is the content offset in columns from the start of the line: the marker's own
    indentation, plus the marker width, plus the spacing after it (1 when the spacing is five
    columns or more, or when the line is blank after the marker). ``content`` is the text of the
    item's first line; it begins with an indented code block when five or more columns follow
    the marker.
    """

    ordered: bool
    delimiter: str
    start: int
    indent: int
    content: str
    blank: bool


def _parse_list_marker(line: str, base: int = 0) -> _ListMarker | None:
    """Return the list item marker that begins ``line``, or None when there is none.

    ``base`` is the absolute column where ``line`` starts. The returned ``indent`` and ``content``
    are relative to that column.
    """
    lead_columns = _indent_columns(line, base)
    if lead_columns >= _INDENT_COLUMNS:
        return None
    body = line.lstrip(_WHITESPACE)
    lead = len(line) - len(body)
    if body[:1] in ("-", "+", "*") and body[1:2] in ("", " ", "\t"):
        ordered, delimiter, start, width = False, body[0], 1, 1
    else:
        match = _ORDERED_MARKER.match(body)
        if match is None or body[match.end() : match.end() + 1] not in ("", " ", "\t"):
            return None
        ordered, delimiter = True, match.group(2)
        start, width = int(match.group(1)), match.end()
    after = body[width:]
    stripped = after.lstrip(_WHITESPACE)
    if not stripped:
        return _ListMarker(ordered, delimiter, start, lead_columns + width + 1, "", True)
    # Columns of spacing after the marker, with tabs advancing to the next 4-column stop.
    marker_end = base + lead_columns + width
    column = marker_end
    for char in after[: len(after) - len(stripped)]:
        column = column + 1 if char == " " else (column // 4 + 1) * 4
    spacing = column - marker_end
    relative_end = marker_end - base
    if spacing >= 5:
        content = " " * (spacing - 1) + stripped
        return _ListMarker(ordered, delimiter, start, relative_end + 1, content, False)
    return _ListMarker(ordered, delimiter, start, relative_end + spacing, stripped, False)


def _match_item(item: Block, rest: str, base: int) -> tuple[str, int] | None:
    """Return ``(rest, column)`` after ``item``'s indentation, or None when it does not continue.

    An item whose marker line is blank has no content yet. A blank line after such a marker ends
    it, so its content may only begin on the next line, and only when that line is indented.
    ``base`` is the absolute column where ``rest`` starts.
    """
    if _is_blank(rest):
        if not item.children and item.attrs["blank_start"]:
            return None
        return rest, base
    indent = item.attrs["indent"]
    if _indent_columns(rest, base) < indent:
        return None
    return _remove_columns(rest, indent, base), base + indent


def _same_list(list_block: Block, marker: _ListMarker) -> bool:
    """True when ``marker`` continues ``list_block``: same bullet, or same ordered delimiter."""
    return (
        list_block.attrs["ordered"] == marker.ordered
        and list_block.attrs["delimiter"] == marker.delimiter
    )


class _Parser:
    """Sequential line processor holding the document, open containers and the open leaf."""

    def __init__(self) -> None:
        self.document = Document()
        # Open containers, outermost first: block quotes, lists and list items. A list sits
        # directly above its items; it may be dangling (no item) after a blank line.
        self._stack: list[Block] = []
        # Paragraph lines are kept as received until the paragraph closes, because the final
        # trailing-whitespace rule applies to the whole paragraph.
        self._open_paragraph: Block | None = None
        self._paragraph_lines: list[str] = []
        # Open multi-line leaf (fenced code, HTML block or indented code) and its content lines.
        # Indented code holds blank lines back in ``_pending_blank`` until it knows they are interior.
        self._open_leaf: Block | None = None
        self._leaf_lines: list[str] = []
        self._pending_blank: list[str] = []
        # Containers whose most recent matched line was blank (used for list looseness), and
        # list items whose definitions-only paragraph was removed, which still counts as content.
        self._ends_blank: set[Block] = set()
        self._emptied: set[Block] = set()

    def feed(self, line: str) -> None:
        depth, rest, column = self._match_containers(line)
        blank = _is_blank(rest)
        matched = self._stack[:depth]
        leaf = self._open_leaf
        # A leaf lives in the deepest open container; it continues only when all of them matched.
        if depth == len(self._stack) and self._continue_open_leaf(rest, column):
            # Blank lines inside fenced code do not count towards looseness.
            fenced = leaf is not None and leaf.type == "code_block" and leaf.attrs["fenced"]
            self._mark_blank(matched, blank and not fenced)
            return
        before = list(self._stack)
        self._open_blocks(depth, rest, column)
        if blank:
            # A blank line inside a block quote does not count towards looseness; the quote is the
            # deepest container it matched.
            quoted = bool(matched) and matched[-1].type == "block_quote"
            self._mark_blank(matched, not quoted)
            # A blank line that leaves an empty item behind still separates it from a next item.
            left_empty = [b for b in before[depth:] if b.type == "list_item" and not b.children]
            self._mark_blank(left_empty, True)
        else:
            # Containers this line matched or opened no longer end with a blank line. Unmatched
            # containers keep their state: the blank line before them still separates content.
            opened = [block for block in self._stack if block not in before]
            self._mark_blank(matched + opened, False)

    def _mark_blank(self, blocks: list[Block], blank: bool) -> None:
        if blank:
            self._ends_blank.update(blocks)
        else:
            self._ends_blank.difference_update(blocks)

    def finish(self) -> Document:
        self._interrupt(0)
        self.document.is_open = False
        return self.document

    def _open_blocks(self, depth: int, rest: str, column: int) -> None:
        """Open the blocks that begin on ``rest`` when ``depth`` containers have matched.

        ``column`` is the absolute column where ``rest`` starts.
        """
        # Block quote starts interrupt paragraphs and can follow one another on the same line.
        while (quoted := _quote_marker(rest, column)) is not None:
            self._interrupt(depth)
            self._open_quote()
            depth += 1
            rest, column = quoted
        if _is_blank(rest):
            self._blank(depth)
            return
        # A setext underline must continue the paragraph's own container, so a lazy line never
        # qualifies. It takes precedence over the thematic break and list item readings.
        if depth == len(self._stack) and self._open_paragraph is not None:
            level = _setext_level(rest, column)
            if level is not None and self._underline_paragraph(level):
                return
        action = self._find_block_start(rest, column)
        if action is not None:
            self._interrupt(depth)
            action()
            return
        if self._start_list_item(depth, rest, column):
            return
        if depth < len(self._stack) and self._open_paragraph is not None:
            # Lazy continuation: the unmatched containers stay open and the text continues the paragraph.
            self._paragraph_lines.append(rest)
            return
        if depth < len(self._stack) or self._ends_with_list():
            self._interrupt(depth)
        self._add_text(rest)

    def _match_containers(self, line: str) -> tuple[int, str, int]:
        """Match open containers from the outside in.

        Return the matched count, the rest of the line, and the absolute column where the rest
        starts.
        """
        depth = 0
        rest = line
        column = 0
        for entry in self._stack:
            if entry.type == "block_quote":
                quoted = _quote_marker(rest, column)
                if quoted is None:
                    break
                rest, column = quoted
            elif entry.type == "list_item":
                matched = _match_item(entry, rest, column)
                if matched is None:
                    break
                rest, column = matched
            # A list consumes no text; it is matched whenever it is reached.
            depth += 1
        return depth, rest, column

    def _find_block_start(self, line: str, column: int) -> Action | None:
        for block_start in _BLOCK_STARTS:
            action = block_start(self, line, column)
            if action is not None:
                return action
        return None

    def _start_list_item(self, depth: int, rest: str, column: int) -> bool:
        """Open a list item when ``rest`` begins one; return False when it does not."""
        marker = _parse_list_marker(rest, column)
        if marker is None:
            return False
        # An item interrupts a paragraph only when all containers matched, it is not empty, and
        # it is a bullet or an ordered list starting at 1.
        if depth == len(self._stack) and self._open_paragraph is not None:
            if marker.blank or (marker.ordered and marker.start != 1):
                return False
        self._open_item(depth, marker, column)
        return True

    def _open_item(self, depth: int, marker: _ListMarker, column: int) -> None:
        self._close_leaf()
        self._close_paragraph()
        self._pop_containers(depth)
        if self._ends_with_list() and _same_list(self._stack[-1], marker):
            list_block = self._stack[-1]
            # A blank line after the previous item separates it from this one: the list is loose.
            if list_block.children and list_block.children[-1] in self._ends_blank:
                list_block.attrs["tight"] = False
        else:
            if self._ends_with_list():
                self._pop_containers(len(self._stack) - 1)
            list_block = self._append_block(self._container(), "list")
            list_block.attrs.update(
                {"ordered": marker.ordered, "delimiter": marker.delimiter, "tight": True}
            )
            if marker.ordered:
                list_block.attrs["start"] = marker.start
            self._stack.append(list_block)
        item = self._append_block(list_block, "list_item")
        item.attrs.update({"indent": marker.indent, "blank_start": marker.blank})
        self._stack.append(item)
        # The item's first line is parsed as the start of its content, which begins at the item's
        # content column.
        self._open_blocks(len(self._stack), marker.content, column + marker.indent)

    def _container(self) -> Block:
        return self._stack[-1] if self._stack else self.document

    def _ends_with_list(self) -> bool:
        return bool(self._stack) and self._stack[-1].type == "list"

    def _pop_containers(self, depth: int) -> None:
        while len(self._stack) > depth:
            self._stack.pop().is_open = False

    def _open_quote(self) -> None:
        self._stack.append(self._append_block(self._container(), "block_quote"))

    def _interrupt(self, depth: int) -> None:
        """Close the open leaf and paragraph, and every open container from ``depth`` on.

        A list left at the new top of the stack has no matched item, so it closes as well.
        """
        self._close_leaf()
        self._close_paragraph()
        self._pop_containers(depth)
        if self._ends_with_list():
            self._pop_containers(len(self._stack) - 1)

    def _blank(self, depth: int) -> None:
        """Close the open leaf and paragraph and the unmatched items for a blank line.

        A list whose item was closed by the blank line stays open, so a following item of the
        same type continues it.
        """
        self._close_leaf()
        self._close_paragraph()
        self._pop_containers(depth)

    def _add_text(self, line: str) -> None:
        if _is_blank(line):
            # A blank line closes the open paragraph and is otherwise ignored.
            self._close_paragraph()
            return
        if self._open_paragraph is None:
            self._open_paragraph = self._append_block(self._container(), "paragraph")
        self._paragraph_lines.append(line)

    def _append_block(self, container: Block, block_type: str) -> Block:
        # A blank line after the item's previous child separates two of its block children.
        if (
            container.type == "list_item"
            and container in self._ends_blank
            and (container.children or container in self._emptied)
        ):
            container.parent.attrs["tight"] = False
        block = Block(type=block_type, parent=container)
        container.children.append(block)
        return block

    def _begin_leaf(self, block_type: str, attrs: dict[str, Any]) -> Block:
        """Open a multi-line leaf block; the caller has already closed any open paragraph."""
        block = self._append_block(self._container(), block_type)
        block.attrs.update(attrs)
        self._open_leaf = block
        self._leaf_lines = []
        self._pending_blank = []
        return block

    def _continue_open_leaf(self, line: str, column: int) -> bool:
        """Route ``line`` into the open leaf. Returns False when the leaf closed without taking it."""
        leaf = self._open_leaf
        if leaf is None:
            return False
        if leaf.type == "html_block":
            return self._continue_html(leaf, line)
        if leaf.attrs["fenced"]:
            return self._continue_fenced(leaf, line, column)
        return self._continue_indented(line, column)

    def _continue_fenced(self, leaf: Block, line: str, column: int) -> bool:
        if _is_closing_fence(line, leaf.attrs["fence_char"], leaf.attrs["fence_length"], column):
            self._close_leaf()
            return True
        self._leaf_lines.append(_remove_columns(line, leaf.attrs["fence_indent"], column))
        return True

    def _continue_indented(self, line: str, column: int) -> bool:
        if _is_blank(line):
            self._pending_blank.append(_remove_columns(line, _INDENT_COLUMNS, column))
            return True
        if _indent_columns(line, column) >= _INDENT_COLUMNS:
            self._leaf_lines.extend(self._pending_blank)
            self._pending_blank = []
            self._leaf_lines.append(_remove_columns(line, _INDENT_COLUMNS, column))
            return True
        # A line with less indentation ends the block; held-back blank lines are not part of it.
        self._close_leaf()
        return False

    def _continue_html(self, leaf: Block, line: str) -> bool:
        kind = leaf.attrs["kind"]
        if kind >= 6 and _is_blank(line):
            self._close_leaf()
            return True
        self._leaf_lines.append(line)
        if kind <= 5 and _html_end_matches(kind, line):
            self._close_leaf()
        return True

    def _close_leaf(self) -> None:
        leaf = self._open_leaf
        if leaf is None:
            return
        leaf.raw_text = "".join(f"{line}\n" for line in self._leaf_lines)
        leaf.is_open = False
        self._open_leaf = None
        self._leaf_lines = []
        self._pending_blank = []

    def _paragraph_text(self) -> str:
        """The open paragraph's text. Leading spaces and tabs are removed from each line; the
        final spaces and tabs of the paragraph are removed. Interior trailing spaces stay for hard
        line breaks."""
        joined = "\n".join(line.lstrip(_WHITESPACE) for line in self._paragraph_lines)
        return joined.rstrip(_WHITESPACE)

    def _store_definitions(self, definitions: list[Any]) -> None:
        for definition in definitions:
            # The first definition for a label wins.
            self.document.refmap.setdefault(
                normalize_label(definition.label),
                (definition.destination, definition.title or ""),
            )

    def _underline_paragraph(self, level: int) -> bool:
        """Turn the open paragraph into a heading of ``level`` when it has content after its
        link reference definitions. Returns False, leaving the paragraph open, when nothing
        remains: the underline is then ordinary text or a thematic break."""
        paragraph = self._open_paragraph
        if paragraph is None:
            return False
        definitions, content = parse_reference_definitions(self._paragraph_text())
        if not content:
            return False
        self._store_definitions(definitions)
        paragraph.type = "heading"
        paragraph.attrs["level"] = level
        paragraph.raw_text = content
        paragraph.is_open = False
        self._open_paragraph = None
        self._paragraph_lines = []
        return True

    def _close_paragraph(self) -> None:
        paragraph = self._open_paragraph
        if paragraph is None:
            return
        definitions, rest = parse_reference_definitions(self._paragraph_text())
        self._store_definitions(definitions)
        paragraph.is_open = False
        self._open_paragraph = None
        self._paragraph_lines = []
        if rest:
            paragraph.raw_text = rest
        else:
            # A paragraph made only of definitions produces no block. Its container still counts
            # as having content, so a blank line after it loosens a list.
            self._emptied.add(paragraph.parent)
            paragraph.parent.children.remove(paragraph)


def _start_indented_code(parser: _Parser, line: str, column: int) -> Action | None:
    # Indented code cannot interrupt a paragraph; an indented line then continues it.
    if parser._open_paragraph is not None:
        return None
    if _indent_columns(line, column) < _INDENT_COLUMNS or _is_blank(line):
        return None

    def start() -> None:
        parser._begin_leaf("code_block", {"fenced": False, "language": None})
        parser._leaf_lines.append(_remove_columns(line, _INDENT_COLUMNS, column))

    return start


def _start_thematic_break(parser: _Parser, line: str, column: int) -> Action | None:
    if not is_thematic_break(line, column):
        return None

    def start() -> None:
        block = parser._append_block(parser._container(), "thematic_break")
        block.is_open = False

    return start


def _start_atx_heading(parser: _Parser, line: str, column: int) -> Action | None:
    heading = parse_atx_heading(line, column)
    if heading is None:
        return None
    level, content = heading

    def start() -> None:
        block = parser._append_block(parser._container(), "heading")
        block.attrs["level"] = level
        block.raw_text = content
        block.is_open = False

    return start


def _parse_fence_open(line: str, base: int = 0) -> tuple[int, str, str] | None:
    """Return ``(indent, fence, info)`` for an opening code fence, otherwise None.

    ``indent`` is the fence's indentation in columns.
    """
    indent = _indent_columns(line, base)
    if indent >= _INDENT_COLUMNS:
        return None
    match = _FENCE_OPEN.match(line.lstrip(_WHITESPACE))
    if match is None:
        return None
    fence, info = match.group(1), match.group(2)
    if fence[0] == "`" and "`" in info:
        return None
    return indent, fence, info.strip(_WHITESPACE)


def _is_closing_fence(line: str, fence_char: str, min_length: int, base: int = 0) -> bool:
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return False
    match = _FENCE_CLOSE.fullmatch(line.lstrip(_WHITESPACE))
    if match is None:
        return False
    run = match.group(1)
    return run[0] == fence_char and len(run) >= min_length


def _start_fenced_code(parser: _Parser, line: str, column: int) -> Action | None:
    opening = _parse_fence_open(line, column)
    if opening is None:
        return None
    indent, fence, info = opening
    words = process_text(info).split()

    def start() -> None:
        parser._begin_leaf(
            "code_block",
            {
                "fenced": True,
                "fence_char": fence[0],
                "fence_length": len(fence),
                "fence_indent": indent,
                "language": words[0] if words else None,
            },
        )

    return start


def _html_start_kind(line: str, base: int = 0) -> int | None:
    """Return the HTML block kind (1 to 7) that ``line`` starts, or None."""
    if _indent_columns(line, base) >= _INDENT_COLUMNS:
        return None
    body = line.lstrip(_WHITESPACE)
    if _HTML_KIND1.match(body):
        return 1
    if body.startswith("<!--"):
        return 2
    if body.startswith("<?"):
        return 3
    # Kind 5 is tested before kind 4, which would otherwise also match "<![CDATA[".
    if body.startswith("<![CDATA["):
        return 5
    if _HTML_KIND4.match(body):
        return 4
    if _HTML_KIND6.match(body):
        return 6
    match = _HTML_KIND7.fullmatch(body)
    if match is not None:
        name = (match.group(1) or match.group(2)).lower()
        if name not in _RAW_TEXT_NAMES:
            return 7
    return None


def _html_end_matches(kind: int, line: str) -> bool:
    """End condition for kinds 1 to 5, tested on a single line."""
    if kind == 1:
        return _HTML_END1.search(line) is not None
    if kind == 2:
        return "-->" in line
    if kind == 3:
        return "?>" in line
    if kind == 4:
        return ">" in line
    return "]]>" in line


def _start_html_block(parser: _Parser, line: str, column: int) -> Action | None:
    kind = _html_start_kind(line, column)
    if kind is None:
        return None
    # Kind 7 cannot interrupt a paragraph; kinds 1 to 6 can.
    if kind == 7 and parser._open_paragraph is not None:
        return None

    def start() -> None:
        parser._begin_leaf("html_block", {"kind": kind})
        parser._leaf_lines.append(line)
        if kind <= 5 and _html_end_matches(kind, line):
            parser._close_leaf()

    return start


_BLOCK_STARTS: tuple[BlockStart, ...] = (
    _start_indented_code,
    _start_thematic_break,
    _start_atx_heading,
    _start_fenced_code,
    _start_html_block,
)
