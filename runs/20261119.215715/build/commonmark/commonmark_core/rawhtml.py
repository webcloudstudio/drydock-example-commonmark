"""Raw inline HTML matching, following the specification's "Raw HTML" grammar.

:func:`match_html_tag` is a pure function. Given the subject and the position of a ``<``, it
returns the index just past a matching open tag, closing tag, HTML comment, processing
instruction, declaration or CDATA section, or None when none starts there. The matched text is
passed through verbatim by the caller.
"""

from __future__ import annotations

import re

_TAG_NAME = r"[A-Za-z][A-Za-z0-9-]*"
_ATTRIBUTE_NAME = r"[A-Za-z_:][A-Za-z0-9_.:-]*"
_UNQUOTED_VALUE = r"[^\"'=<>`\x00-\x20]+"
_SINGLE_QUOTED_VALUE = r"'[^']*'"
_DOUBLE_QUOTED_VALUE = r'"[^"]*"'
_ATTRIBUTE_VALUE = rf"(?:{_UNQUOTED_VALUE}|{_SINGLE_QUOTED_VALUE}|{_DOUBLE_QUOTED_VALUE})"

# Optional spaces and tabs with up to one line ending; required whitespace before an attribute is
# at least one space, tab or line ending under the same rule.
_OPTIONAL_WS = r"[ \t]*(?:\n[ \t]*)?"
_REQUIRED_WS = r"(?:[ \t]+(?:\n[ \t]*)?|\n[ \t]*)"

_ATTRIBUTE = rf"{_REQUIRED_WS}{_ATTRIBUTE_NAME}(?:{_OPTIONAL_WS}={_OPTIONAL_WS}{_ATTRIBUTE_VALUE})?"
_OPEN_TAG = rf"<{_TAG_NAME}(?:{_ATTRIBUTE})*{_OPTIONAL_WS}/?>"
_CLOSING_TAG = rf"</{_TAG_NAME}{_OPTIONAL_WS}>"
_COMMENT = r"<!-->|<!--->|<!--.*?-->"
_PROCESSING_INSTRUCTION = r"<\?.*?\?>"
_DECLARATION = r"<![A-Za-z][^>]*>"
_CDATA = r"<!\[CDATA\[.*?\]\]>"

_RAW_HTML = re.compile(
    "|".join(
        f"(?:{pattern})"
        for pattern in (
            _OPEN_TAG,
            _CLOSING_TAG,
            _COMMENT,
            _PROCESSING_INSTRUCTION,
            _DECLARATION,
            _CDATA,
        )
    ),
    re.DOTALL,
)


def match_html_tag(text: str, pos: int) -> int | None:
    """Return the index just past the raw HTML construct starting at ``pos``, or None."""
    match = _RAW_HTML.match(text, pos)
    return match.end() if match is not None else None
