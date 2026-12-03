"""Phase 2: inline parsing of paragraph and heading text.

``parse_inlines`` receives the raw content of one leaf block (already stripped of leading and
trailing spaces and tabs) and the reference map from phase 1. It scans left to right. A character
class table names the trigger characters; each trigger has an optional handler, and a handler that
does not consume input leaves its trigger as literal text. Runs of non-trigger characters become a
single text node. Block structure is never revisited here.

Handlers for backslash escapes, entity references and line endings are provided by this module.
Later stories register handlers for the remaining triggers with :func:`register_handler`.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from commonmark_core.autolinks import match_autolink
from commonmark_core.codespans import backtick_run_end, match_code_span
from commonmark_core.emphasis import Delimiter, DelimiterStack, delimiter_flags, process_emphasis
from commonmark_core.entities import decode_entity_at
from commonmark_core.escapes import ASCII_PUNCTUATION, BACKSLASH
from commonmark_core.linkparse import InlineLinkTail, normalize_label, parse_inline_link, parse_label
from commonmark_core.rawhtml import match_html_tag
from commonmark_core.textutil import encode_url, escape_html

# Characters that can begin an inline construct. Anything else is ordinary text.
TRIGGERS = frozenset("\n\\`&<*_[]!")
_LINE_FEED = "\n"
_AMPERSAND = "&"
_SPACES = frozenset(" \t")


@dataclass(eq=False)
class Inline:
    """An inline node: ``type`` names the node (``text``, ``softbreak``, ``emph``, ...)."""

    type: str
    text: str = ""
    children: list[Inline] = field(default_factory=list)
    attrs: dict[str, Any] = field(default_factory=dict)


Node = Inline


class InlineParser:
    """Scanner state for one leaf block: the subject, the position, the reference map and the nodes."""

    def __init__(self, subject: str, refmap: dict[str, tuple[str, str]]) -> None:
        self.subject = subject
        self.pos = 0
        self.refmap = refmap
        self.nodes: list[Inline] = []
        self.delimiters = DelimiterStack()

    def char_at(self, index: int) -> str | None:
        """The character at ``index``, or None past the end of the subject."""
        if 0 <= index < len(self.subject):
            return self.subject[index]
        return None

    def add_text(self, text: str) -> None:
        """Append text, merging it into a directly preceding text node.

        Delimiter text nodes are never merged into: each run keeps its own node so the delimiter
        stack can find it.
        """
        if not text:
            return
        if self.nodes and self.nodes[-1].type == "text" and not self.nodes[-1].attrs.get("delimiter"):
            self.nodes[-1].text += text
        else:
            self.nodes.append(Inline(type="text", text=text))

    def add_node(self, node: Inline) -> None:
        self.nodes.append(node)

    def strip_trailing_spaces(self) -> None:
        """Remove spaces and tabs at the end of the text directly before the current position."""
        if not self.nodes or self.nodes[-1].type != "text":
            return
        last = self.nodes[-1]
        last.text = last.text.rstrip(" \t")
        if not last.text:
            self.nodes.pop()


Handler = Callable[[InlineParser], bool]

_handlers: dict[str, Handler] = {}


def register_handler(char: str, fn: Handler) -> None:
    """Register ``fn`` for trigger character ``char``.

    ``fn`` receives the parser, positioned at ``char``. It returns True when it consumed input
    (advancing ``parser.pos`` and appending nodes), or False to leave ``char`` as literal text.
    """
    if len(char) != 1 or char not in TRIGGERS:
        raise ValueError(f"not an inline trigger character: {char!r}")
    _handlers[char] = fn


def parse_inlines(text: str, refmap: dict[str, tuple[str, str]]) -> list[Inline]:
    """Parse the raw content of one paragraph or heading into inline nodes."""
    parser = InlineParser(text, refmap)
    _scan(parser)
    # End of the inline text: process emphasis over the whole stack; leftover delimiters stay text.
    process_emphasis(parser.delimiters, parser.nodes, None, _emphasis_node)
    return _merge_text(parser.nodes)


def _emphasis_node(kind: str, children: list[Inline]) -> Inline:
    return Inline(type=kind, children=children)


def _merge_text(nodes: list[Inline]) -> list[Inline]:
    """Join adjacent text nodes, here and in the children of emphasis and link nodes."""
    merged: list[Inline] = []
    for node in nodes:
        node.attrs.pop("delimiter", None)
        node.attrs.pop("bracket_pos", None)
        if node.children:
            node.children = _merge_text(node.children)
        if node.type == "text" and merged and merged[-1].type == "text":
            merged[-1].text += node.text
        else:
            merged.append(node)
    return merged


def _delimiter_run(parser: InlineParser) -> bool:
    """A run of ``*`` or ``_`` becomes a text node and a delimiter stack entry."""
    subject = parser.subject
    start = parser.pos
    char = subject[start]
    end = start
    while end < len(subject) and subject[end] == char:
        end += 1
    before = subject[start - 1] if start > 0 else None
    after = subject[end] if end < len(subject) else None
    can_open, can_close = delimiter_flags(char, before, after)
    node = Inline(type="text", text=subject[start:end], attrs={"delimiter": True})
    parser.add_node(node)
    parser.delimiters.push(
        Delimiter(
            char=char,
            node=node,
            original=end - start,
            count=end - start,
            can_open=can_open,
            can_close=can_close,
        )
    )
    parser.pos = end
    return True


def _scan(parser: InlineParser) -> None:
    subject = parser.subject
    while parser.pos < len(subject):
        char = subject[parser.pos]
        if char not in TRIGGERS:
            start = parser.pos
            end = start
            while end < len(subject) and subject[end] not in TRIGGERS:
                end += 1
            parser.add_text(subject[start:end])
            parser.pos = end
            continue
        handler = _handlers.get(char)
        before = parser.pos
        if handler is not None and handler(parser):
            if parser.pos == before:
                raise RuntimeError(f"inline handler for {char!r} consumed no input")
            continue
        parser.add_text(char)
        parser.pos += 1


def _backslash(parser: InlineParser) -> bool:
    """A backslash before ASCII punctuation yields that character; otherwise it is literal."""
    following = parser.char_at(parser.pos + 1)
    if following is None or following not in ASCII_PUNCTUATION:
        return False
    parser.add_text(following)
    parser.pos += 2
    return True


def _ampersand(parser: InlineParser) -> bool:
    """A valid entity or numeric character reference yields its replacement text."""
    decoded = decode_entity_at(parser.subject, parser.pos)
    if decoded is None:
        return False
    replacement, end = decoded
    parser.add_text(replacement)
    parser.pos = end
    return True


def _line_ending(parser: InlineParser) -> bool:
    """A line ending is a hard break after a backslash or two or more spaces, else a soft break.

    Spaces at the start of the next line are removed in every case. A hard break is never made
    here at the end of a block: the block parser has already stripped it.
    """
    subject = parser.subject
    line_end = parser.pos
    backslashes = 0
    index = line_end - 1
    while index >= 0 and subject[index] == BACKSLASH:
        backslashes += 1
        index -= 1
    spaces = 0
    index = line_end - 1
    while index >= 0 and subject[index] == " ":
        spaces += 1
        index -= 1

    if backslashes % 2 == 1:
        # The final backslash is an unescaped one in the source; it does not appear in the output.
        _remove_last_backslash(parser)
        parser.add_node(Inline(type="hard_break"))
    else:
        parser.strip_trailing_spaces()
        if spaces >= 2:
            parser.add_node(Inline(type="hard_break"))
        else:
            parser.add_node(Inline(type="softbreak", text=_LINE_FEED))

    parser.pos += 1
    while parser.char_at(parser.pos) in _SPACES:
        parser.pos += 1
    return True


def _remove_last_backslash(parser: InlineParser) -> None:
    """Drop the literal backslash that the scanner emitted just before this line ending."""
    last = parser.nodes[-1]
    last.text = last.text[:-1]
    if not last.text:
        parser.nodes.pop()


def _backtick(parser: InlineParser) -> bool:
    """A backtick string opens a code span closed by an equal-length string; otherwise it is literal."""
    start = parser.pos
    run_end = backtick_run_end(parser.subject, start)
    matched = match_code_span(parser.subject, start)
    if matched is None:
        # No closer of equal length: the whole opening string is literal text.
        parser.add_text(parser.subject[start:run_end])
        parser.pos = run_end
        return True
    content, end = matched
    parser.add_node(Inline(type="code", text=content))
    parser.pos = end
    return True


def _angle(parser: InlineParser) -> bool:
    """An autolink or a raw HTML construct starting at ``<``; the leftmost construct wins."""
    start = parser.pos
    autolink = match_autolink(parser.subject, start)
    if autolink is not None:
        label = Inline(type="text", text=autolink.label)
        parser.add_node(
            Inline(
                type="link",
                children=[label],
                attrs={"destination": autolink.destination, "title": None},
            )
        )
        parser.pos = autolink.end
        return True
    end = match_html_tag(parser.subject, start)
    if end is not None:
        parser.add_node(Inline(type="html", text=parser.subject[start:end]))
        parser.pos = end
        return True
    return False


def _open_bracket(parser: InlineParser) -> bool:
    """A ``[`` is literal text and also an entry on the delimiter stack, marking a possible link.

    The source index of the ``[`` is kept so a shortcut reference can read its raw label back.
    """
    node = Inline(type="text", text="[", attrs={"delimiter": True, "bracket_pos": parser.pos})
    parser.add_node(node)
    parser.delimiters.push(
        Delimiter(char="[", node=node, original=1, count=1, can_open=True, can_close=False)
    )
    parser.pos += 1
    return True


def _open_bang(parser: InlineParser) -> bool:
    """A ``!`` directly before ``[`` opens an image; any other ``!`` is literal text.

    The image opener is a ``[`` entry on the delimiter stack marked ``image``. Its ``bracket_pos``
    is the index of the ``[``, so a shortcut image can read its raw label back.
    """
    start = parser.pos
    if parser.char_at(start + 1) != "[":
        return False
    node = Inline(type="text", text="![", attrs={"delimiter": True, "bracket_pos": start + 1})
    parser.add_node(node)
    parser.delimiters.push(
        Delimiter(
            char="[",
            node=node,
            original=2,
            count=2,
            can_open=True,
            can_close=False,
            image=True,
        )
    )
    parser.pos += 2
    return True


def _find_bracket_opener(stack: DelimiterStack) -> Delimiter | None:
    """The nearest ``[`` or ``![`` entry, searching back from the top of the stack.

    Emphasis delimiters are passed over; they are not bracket openers.
    """
    entry = stack.top
    while entry is not None:
        if entry.char == "[":
            return entry
        entry = entry.prev
    return None


def _close_bracket(parser: InlineParser) -> bool:
    """The look-for-link-or-image procedure, run when a ``]`` is reached."""
    closer_pos = parser.pos
    opener = _find_bracket_opener(parser.delimiters)
    if opener is None:
        return _literal_close_bracket(parser)
    if not opener.active:
        parser.delimiters.remove(opener)
        return _literal_close_bracket(parser)

    tail = parse_inline_link(parser.subject, closer_pos + 1)
    if tail is None:
        tail = _reference_tail(parser, opener, closer_pos)
    if tail is None:
        parser.delimiters.remove(opener)
        return _literal_close_bracket(parser)

    _build_link(parser, opener, tail)
    parser.pos = tail.end
    return True


def _reference_tail(parser: InlineParser, opener: Delimiter, closer_pos: int) -> InlineLinkTail | None:
    """Resolve the full, collapsed or shortcut reference form after ``]`` at ``closer_pos``.

    A label immediately after ``]`` decides the form: a valid label makes a full reference, and
    ``[]`` makes a collapsed one, which uses the link text as the label. The label must be defined
    to form a link; when a label follows, the text is never tried as a shortcut. With no label
    following, the text itself is the label of a shortcut reference.
    """
    subject = parser.subject
    after = closer_pos + 1
    if subject.startswith("[]", after):
        label = _text_label(parser, opener, closer_pos)
        end = after + 2
    else:
        following = parse_label(subject, after)
        if following is not None:
            label, end = following
        else:
            label = _text_label(parser, opener, closer_pos)
            end = after
    if label is None:
        return None
    definition = parser.refmap.get(normalize_label(label))
    if definition is None:
        return None
    destination, title = definition
    return InlineLinkTail(destination=destination, title=title or None, end=end)


def _text_label(parser: InlineParser, opener: Delimiter, closer_pos: int) -> str | None:
    """The raw link text as a label, or None when the text is not a valid label on its own."""
    start = opener.node.attrs["bracket_pos"]
    parsed = parse_label(parser.subject, start)
    if parsed is None or parsed[1] != closer_pos + 1:
        return None
    return parsed[0]


def _literal_close_bracket(parser: InlineParser) -> bool:
    parser.add_text("]")
    parser.pos += 1
    return True


def _build_link(parser: InlineParser, opener: Delimiter, tail: InlineLinkTail) -> None:
    """Turn the inlines after ``opener`` into a link node, then deactivate earlier ``[`` openers."""
    process_emphasis(parser.delimiters, parser.nodes, opener, _emphasis_node)

    opener_index = _node_index(parser.nodes, opener.node)
    children = parser.nodes[opener_index + 1 :]
    attrs: dict[str, Any] = {"destination": encode_url(tail.destination), "title": tail.title}
    if opener.image:
        node = Inline(type="image", children=children, attrs=attrs)
        node.attrs["alt"] = plain_text(children)
    else:
        node = Inline(type="link", children=children, attrs=attrs)
    parser.nodes[opener_index:] = [node]
    parser.delimiters.remove(opener)

    if not opener.image:
        # Links cannot contain other links: every earlier, non-image "[" opener becomes inactive.
        # Images do not deactivate anything, so an image may sit inside a link's bracket pair.
        entry = opener.prev
        while entry is not None:
            if entry.char == "[" and not entry.image:
                entry.active = False
            entry = entry.prev


def plain_text(nodes: list[Inline]) -> str:
    """The plain-string content of ``nodes``, used for an image's ``alt`` attribute.

    Emphasis and link formatting are dropped and their text kept; nested images contribute their
    alt text; code span content is kept; raw HTML is omitted. Line endings become newlines. The
    result is unescaped: the renderer escapes it.
    """
    parts: list[str] = []
    for node in nodes:
        if node.type == "text" or node.type == "code":
            parts.append(node.text)
        elif node.type == "image":
            parts.append(node.attrs["alt"])
        elif node.type in ("softbreak", "hard_break"):
            parts.append(_LINE_FEED)
        elif node.type == "html":
            continue
        else:
            parts.append(plain_text(node.children))
    return "".join(parts)


def _node_index(nodes: list[Inline], target: Inline) -> int:
    for index, node in enumerate(nodes):
        if node is target:
            return index
    raise ValueError("bracket opener node is not in the inline list")


_handlers[BACKSLASH] = _backslash
_handlers[_AMPERSAND] = _ampersand
_handlers[_LINE_FEED] = _line_ending
_handlers["`"] = _backtick
_handlers["<"] = _angle
_handlers["*"] = _delimiter_run
_handlers["_"] = _delimiter_run
_handlers["["] = _open_bracket
_handlers["]"] = _close_bracket
_handlers["!"] = _open_bang


def render_inlines(nodes: list[Inline]) -> str:
    """Serialize inline nodes to HTML. Text is escaped; a soft break renders as a newline."""
    return "".join(_render_node(node) for node in nodes)


def _render_node(node: Inline) -> str:
    if node.type == "text":
        return escape_html(node.text)
    if node.type == "softbreak":
        return _LINE_FEED
    if node.type == "hard_break":
        return "<br />\n"
    if node.type == "emph":
        return f"<em>{render_inlines(node.children)}</em>"
    if node.type == "strong":
        return f"<strong>{render_inlines(node.children)}</strong>"
    if node.type == "code":
        return f"<code>{escape_html(node.text)}</code>"
    if node.type == "html":
        # Raw HTML is passed through verbatim, without escaping.
        return node.text
    if node.type == "link":
        href = escape_html(node.attrs["destination"])
        title = node.attrs.get("title")
        title_attr = f' title="{escape_html(title)}"' if title else ""
        return f'<a href="{href}"{title_attr}>{render_inlines(node.children)}</a>'
    if node.type == "image":
        src = escape_html(node.attrs["destination"])
        alt = escape_html(node.attrs["alt"])
        title = node.attrs.get("title")
        title_attr = f' title="{escape_html(title)}"' if title else ""
        return f'<img src="{src}" alt="{alt}"{title_attr} />'
    # Node kinds from later stories render through their own branches.
    return ""
