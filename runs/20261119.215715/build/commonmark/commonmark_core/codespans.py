"""Code span matching: a backtick string, the content, and an equal-length closing backtick string.

:func:`match_code_span` is a pure function over the subject text. It returns the normalized
content and the index just past the closing string, or None when no closer of equal length
exists. The caller then emits the opening backtick string as literal text.
"""

from __future__ import annotations

_BACKTICK = "`"
_SPACE = " "
_LINE_FEED = "\n"


def backtick_run_end(text: str, pos: int) -> int:
    """Index just past the maximal run of backticks that starts at ``pos``."""
    end = pos
    while end < len(text) and text[end] == _BACKTICK:
        end += 1
    return end


def match_code_span(text: str, pos: int) -> tuple[str, int] | None:
    """Match a code span whose opening backtick string starts at ``pos``.

    Returns ``(content, end)``: ``content`` has line endings replaced by spaces and one space
    stripped from each side when both sides are spaces and the content is not all spaces; ``end``
    indexes just past the closing backtick string. Returns None when no closing string of exactly
    the same length follows.
    """
    open_end = backtick_run_end(text, pos)
    length = open_end - pos
    search = open_end
    while True:
        found = text.find(_BACKTICK, search)
        if found == -1:
            return None
        close_end = backtick_run_end(text, found)
        if close_end - found == length:
            return normalize_content(text[open_end:found]), close_end
        search = close_end


def normalize_content(raw: str) -> str:
    """Apply the specification's code span content normalization to ``raw``."""
    content = raw.replace(_LINE_FEED, _SPACE)
    if (
        len(content) >= 2
        and content[0] == _SPACE
        and content[-1] == _SPACE
        and content.strip(_SPACE) != ""
    ):
        return content[1:-1]
    return content
