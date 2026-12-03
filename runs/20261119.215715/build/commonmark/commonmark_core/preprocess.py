"""Input normalization and line splitting (string operations only)."""

from __future__ import annotations

NULL_CHAR = "\x00"
REPLACEMENT_CHAR = "�"


def normalize_input(text: str) -> str:
    """Replace every U+0000 with U+FFFD."""
    return text.replace(NULL_CHAR, REPLACEMENT_CHAR)


def split_lines(text: str) -> list[str]:
    """Split on LF, CR not followed by LF, or CRLF.

    Line terminators are removed. A final line ending does not produce an empty trailing line,
    and the empty string yields no lines.
    """
    lines: list[str] = []
    current: list[str] = []
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if char == "\n":
            lines.append("".join(current))
            current = []
        elif char == "\r":
            lines.append("".join(current))
            current = []
            if index + 1 < length and text[index + 1] == "\n":
                index += 1
        else:
            current.append(char)
        index += 1
    if current:
        lines.append("".join(current))
    return lines
