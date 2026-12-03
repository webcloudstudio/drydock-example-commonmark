"""Autolink matching: URI autolinks and email autolinks written between angle brackets.

:func:`match_autolink` is a pure function over the subject text. It returns the raw label, the
destination (percent-encoded but not yet HTML-escaped) and the end index, or None when the text
at ``pos`` is not an autolink.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from commonmark_core.textutil import encode_url

# Scheme: 2 to 32 characters, an ASCII letter then letters, digits, "+", "." or "-".
# Rest of the URI: zero or more characters other than ASCII control characters, space, "<", ">".
_URI_AUTOLINK = re.compile(r"<([A-Za-z][A-Za-z0-9+.\-]{1,31}):[^\x00-\x20<>\x7f]*>")

# The non-normative HTML5 email regex given in the specification, anchored by the brackets.
_EMAIL_AUTOLINK = re.compile(
    r"<("
    r"[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+"
    r"@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*"
    r")>"
)


@dataclass(frozen=True)
class AutolinkMatch:
    """A matched autolink. ``label`` is the raw URI or address; ``destination`` is percent-encoded."""

    label: str
    destination: str
    end: int


def match_autolink(text: str, pos: int) -> AutolinkMatch | None:
    """Match a URI or email autolink whose ``<`` is at ``pos``."""
    uri = _URI_AUTOLINK.match(text, pos)
    if uri is not None:
        label = uri.group(0)[1:-1]
        return AutolinkMatch(label=label, destination=encode_url(label), end=uri.end())

    email = _EMAIL_AUTOLINK.match(text, pos)
    if email is not None:
        address = email.group(1)
        return AutolinkMatch(
            label=address,
            destination=encode_url("mailto:" + address),
            end=email.end(),
        )
    return None
