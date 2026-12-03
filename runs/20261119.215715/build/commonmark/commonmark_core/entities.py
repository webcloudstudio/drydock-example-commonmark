"""Entity and numeric character reference decoding.

Named references use the standard library HTML5 entity table (``html.entities.html5``), which
includes entities that map to more than one code point. No Markdown library is used.
"""

from __future__ import annotations

from html.entities import html5

REPLACEMENT_CHAR = "�"
AMPERSAND = "&"
MAX_DECIMAL_DIGITS = 7
MAX_HEX_DIGITS = 6
_MAX_CODE_POINT = 0x10FFFF
_SURROGATE_RANGE = range(0xD800, 0xDFFF + 1)


def decode_entity_at(text: str, pos: int) -> tuple[str, int] | None:
    """Decode the character reference starting at ``text[pos]``.

    Returns ``(replacement, end)``, where ``end`` is the index just past the terminating
    semicolon. Returns None when no valid reference starts at ``pos``.
    """
    if not 0 <= pos < len(text) or text[pos] != AMPERSAND:
        return None
    if text[pos + 1 : pos + 2] == "#":
        return _decode_numeric(text, pos)
    return _decode_named(text, pos)


def unescape_entities(s: str) -> str:
    """Replace every valid character reference in ``s``; invalid references stay literal."""
    result: list[str] = []
    index = 0
    length = len(s)
    while index < length:
        decoded = decode_entity_at(s, index)
        if decoded is None:
            result.append(s[index])
            index += 1
        else:
            replacement, index = decoded
            result.append(replacement)
    return "".join(result)


def _decode_named(text: str, pos: int) -> tuple[str, int] | None:
    end = pos + 1
    while end < len(text) and text[end].isascii() and text[end].isalnum():
        end += 1
    if end >= len(text) or text[end] != ";":
        return None
    value = html5.get(text[pos + 1 : end + 1])
    if value is None:
        return None
    return value, end + 1


def _decode_numeric(text: str, pos: int) -> tuple[str, int] | None:
    start = pos + 2
    is_hex = text[start : start + 1] in ("x", "X")
    if is_hex:
        start += 1
    end = start
    while end < len(text) and _is_digit(text[end], is_hex):
        end += 1
    digits = text[start:end]
    max_digits = MAX_HEX_DIGITS if is_hex else MAX_DECIMAL_DIGITS
    if not digits or len(digits) > max_digits:
        return None
    if end >= len(text) or text[end] != ";":
        return None
    code_point = int(digits, 16 if is_hex else 10)
    return _code_point_to_text(code_point), end + 1


def _is_digit(char: str, is_hex: bool) -> bool:
    if is_hex:
        return char in "0123456789abcdefABCDEF"
    return char in "0123456789"


def _code_point_to_text(code_point: int) -> str:
    if code_point == 0 or code_point > _MAX_CODE_POINT or code_point in _SURROGATE_RANGE:
        return REPLACEMENT_CHAR
    return chr(code_point)
