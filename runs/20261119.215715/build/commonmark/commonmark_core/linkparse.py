"""Link label, destination and title parsing, shared by reference definitions and inline links.

Each ``parse_*`` function takes the text and a start index and returns ``(value, end)``, where
``end`` is the index just past the construct, or None when no construct starts there. Destinations
and titles have backslash escapes and entity references applied; labels are returned raw and are
normalized with :func:`normalize_label` when used as reference map keys.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from commonmark_core.entities import decode_entity_at
from commonmark_core.escapes import ASCII_PUNCTUATION

MAX_LABEL_LENGTH = 999
_LINE_SPACE = " \t"
_BLANK_LINE = re.compile(r"\n[ \t]*\n")
_LABEL_SPACE = re.compile(r"[ \t\r\n]+")


@dataclass(frozen=True)
class ReferenceDefinition:
    """One parsed link reference definition; ``end`` indexes just past its line ending."""

    label: str
    destination: str
    title: str | None
    end: int


def process_text(raw: str) -> str:
    """Apply backslash escapes and entity references in one left-to-right pass.

    An escaped ``\\&`` stays a literal ``&``, so an entity written after a backslash is not decoded.
    """
    result: list[str] = []
    index = 0
    length = len(raw)
    while index < length:
        char = raw[index]
        if char == "\\" and index + 1 < length and raw[index + 1] in ASCII_PUNCTUATION:
            result.append(raw[index + 1])
            index += 2
            continue
        if char == "&":
            decoded = decode_entity_at(raw, index)
            if decoded is not None:
                replacement, index = decoded
                result.append(replacement)
                continue
        result.append(char)
        index += 1
    return "".join(result)


def normalize_label(label: str) -> str:
    """Reference map key: trim, collapse internal whitespace runs to one space, then casefold."""
    return _LABEL_SPACE.sub(" ", label.strip(" \t\r\n")).casefold()


def parse_label(text: str, pos: int) -> tuple[str, int] | None:
    """Parse ``[label]`` at ``pos``; the label is raw text between the brackets."""
    length = len(text)
    if pos >= length or text[pos] != "[":
        return None
    index = pos + 1
    while index < length:
        char = text[index]
        if char == "\\" and index + 1 < length and text[index + 1] in ASCII_PUNCTUATION:
            index += 2
            continue
        if char == "[":
            return None
        if char == "]":
            label = text[pos + 1 : index]
            if len(label) > MAX_LABEL_LENGTH or not label.strip():
                return None
            return label, index + 1
        index += 1
    return None


def parse_destination(text: str, pos: int) -> tuple[str, int] | None:
    """Parse a link destination at ``pos``, in angle or bare form."""
    length = len(text)
    if pos < length and text[pos] == "<":
        index = pos + 1
        while index < length:
            char = text[index]
            if char == "\\" and index + 1 < length and text[index + 1] in ASCII_PUNCTUATION:
                index += 2
                continue
            if char in "\n<":
                return None
            if char == ">":
                return process_text(text[pos + 1 : index]), index + 1
            index += 1
        return None

    index = pos
    depth = 0
    while index < length:
        char = text[index]
        if char == "\\" and index + 1 < length and text[index + 1] in ASCII_PUNCTUATION:
            index += 2
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            if depth == 0:
                break
            depth -= 1
        elif char == " " or ord(char) < 0x20 or char == "\x7f":
            break
        index += 1
    if index == pos or depth != 0:
        return None
    return process_text(text[pos:index]), index


def parse_title(text: str, pos: int) -> tuple[str, int] | None:
    """Parse a double-quoted, single-quoted or parenthesized title at ``pos``."""
    length = len(text)
    if pos >= length:
        return None
    opener = text[pos]
    closer = {'"': '"', "'": "'", "(": ")"}.get(opener)
    if closer is None:
        return None
    index = pos + 1
    while index < length:
        char = text[index]
        if char == "\\" and index + 1 < length and text[index + 1] in ASCII_PUNCTUATION:
            index += 2
            continue
        if opener == "(" and char == "(":
            return None
        if char == closer:
            raw = text[pos + 1 : index]
            if _BLANK_LINE.search(raw):
                return None
            return process_text(raw), index + 1
        index += 1
    return None


def parse_reference_definition(text: str, pos: int) -> ReferenceDefinition | None:
    """Parse one link reference definition whose ``[`` is at ``pos``."""
    label_result = parse_label(text, pos)
    if label_result is None:
        return None
    label, index = label_result
    if index >= len(text) or text[index] != ":":
        return None

    index = _skip_space_and_one_newline(text, index + 1)
    destination_result = parse_destination(text, index)
    if destination_result is None:
        return None
    destination, after_destination = destination_result

    # A title must be separated from the destination by whitespace.
    title_start = _skip_space_and_one_newline(text, after_destination)
    if title_start > after_destination and title_start < len(text):
        title_result = parse_title(text, title_start)
        if title_result is not None:
            title, after_title = title_result
            end = _line_end(text, after_title)
            if end is not None:
                return ReferenceDefinition(label, destination, title, end)

    # Without a usable title, the destination must end its line.
    end = _line_end(text, after_destination)
    if end is None:
        return None
    return ReferenceDefinition(label, destination, None, end)


def parse_reference_definitions(text: str) -> tuple[list[ReferenceDefinition], str]:
    """Consume the definitions at the start of a paragraph and return them with the remainder."""
    definitions: list[ReferenceDefinition] = []
    pos = 0
    length = len(text)
    while True:
        index = pos
        while index < length and text[index] == " " and index - pos < 3:
            index += 1
        if index >= length or text[index] != "[":
            break
        definition = parse_reference_definition(text, index)
        if definition is None:
            break
        definitions.append(definition)
        pos = definition.end
    return definitions, text[pos:]


@dataclass(frozen=True)
class InlineLinkTail:
    """The ``(destination "title")`` part of an inline link; ``end`` indexes just past the ``)``."""

    destination: str
    title: str | None
    end: int


def parse_inline_link(text: str, pos: int) -> InlineLinkTail | None:
    """Parse the parenthesized tail of an inline link whose ``(`` is at ``pos``.

    The grammar is ``(``, optional whitespace, optional destination, optional title (separated
    from the destination by whitespace), optional whitespace and ``)``. Whitespace means spaces,
    tabs and at most one line ending. An empty destination is allowed when ``)`` follows directly.
    Returns None when the tail does not match.
    """
    if pos >= len(text) or text[pos] != "(":
        return None
    index = _skip_space_and_one_newline(text, pos + 1)
    destination = ""
    destination_result = parse_destination(text, index)
    if destination_result is not None:
        destination, index = destination_result
    elif index >= len(text) or text[index] != ")":
        return None

    title: str | None = None
    title_start = _skip_space_and_one_newline(text, index)
    if title_start > index and title_start < len(text) and text[title_start] in "\"'(":
        title_result = parse_title(text, title_start)
        if title_result is None:
            return None
        title, index = title_result

    close = _skip_space_and_one_newline(text, index)
    if close >= len(text) or text[close] != ")":
        return None
    return InlineLinkTail(destination=destination, title=title, end=close + 1)


def _skip_space_and_one_newline(text: str, pos: int) -> int:
    index = pos
    while index < len(text) and text[index] in _LINE_SPACE:
        index += 1
    if index < len(text) and text[index] == "\n":
        index += 1
        while index < len(text) and text[index] in _LINE_SPACE:
            index += 1
    return index


def _line_end(text: str, pos: int) -> int | None:
    """Return the index after the line ending at or after ``pos``, or None if text follows."""
    index = pos
    while index < len(text) and text[index] in _LINE_SPACE:
        index += 1
    if index == len(text):
        return index
    if text[index] == "\n":
        return index + 1
    return None
