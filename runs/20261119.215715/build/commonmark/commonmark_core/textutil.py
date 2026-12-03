"""HTML escaping and URL percent-encoding helpers."""

from __future__ import annotations

import urllib.parse

# Characters left as-is by encode_url: ASCII letters, digits and the URL delimiters that carry
# structure. Space, backslash, brackets, backtick, control characters, quotes, angle brackets, a
# lone "%" and non-ASCII characters are percent-encoded, as the specification's autolink examples
# show (for example "[" becomes "%5B").
_URL_SAFE = frozenset(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    "-._~:/?#@!$&'()*+,;="
)
_HEX_DIGITS = frozenset("0123456789abcdefABCDEF")


def escape_html(text: str) -> str:
    """Escape ``&``, ``<``, ``>`` and ``"`` for use in HTML text and attribute values."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def encode_url(url: str) -> str:
    """Percent-encode characters outside the safe set as UTF-8 bytes.

    Existing ``%XX`` escapes (two hex digits after ``%``) are left unchanged; any other ``%`` is
    encoded as ``%25``.
    """
    result: list[str] = []
    index = 0
    length = len(url)
    while index < length:
        char = url[index]
        if char == "%" and _is_hex_pair(url, index + 1):
            result.append(url[index : index + 3])
            index += 3
            continue
        if char in _URL_SAFE:
            result.append(char)
        else:
            result.append(urllib.parse.quote(char, safe=""))
        index += 1
    return "".join(result)


def _is_hex_pair(url: str, start: int) -> bool:
    pair = url[start : start + 2]
    return len(pair) == 2 and all(c in _HEX_DIGITS for c in pair)
