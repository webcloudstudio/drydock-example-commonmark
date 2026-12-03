"""Backslash escape helpers shared by the inline scanner, link parsing and info strings."""

from __future__ import annotations

import string

BACKSLASH = "\\"
ASCII_PUNCTUATION = frozenset(string.punctuation)


def unescape_backslashes(s: str) -> str:
    """Replace each backslash-escaped ASCII punctuation character with that character.

    A backslash before anything else, or at the end of the string, stays literal. An escaped
    backslash consumes the escaping, so the character after it is not escaped.
    """
    result: list[str] = []
    index = 0
    length = len(s)
    while index < length:
        char = s[index]
        if char == BACKSLASH and index + 1 < length and s[index + 1] in ASCII_PUNCTUATION:
            result.append(s[index + 1])
            index += 2
        else:
            result.append(char)
            index += 1
    return "".join(result)


def is_escaped(text: str, pos: int) -> bool:
    """Return True iff ``text[pos]`` is ASCII punctuation preceded by an odd-length backslash run."""
    if not 0 <= pos < len(text) or text[pos] not in ASCII_PUNCTUATION:
        return False
    run = 0
    index = pos - 1
    while index >= 0 and text[index] == BACKSLASH:
        run += 1
        index -= 1
    return run % 2 == 1
