"""Process entry point: UTF-8 Markdown on stdin, HTML on stdout.

Undecodable input bytes become U+FFFD so that the process exits with status 0.
"""

from __future__ import annotations

import sys

from commonmark_core import markdown_to_html


def convert(data: bytes) -> bytes:
    """Decode UTF-8 bytes (replacing invalid sequences), convert, and encode the HTML as UTF-8."""
    text = data.decode("utf-8", errors="replace")
    return markdown_to_html(text).encode("utf-8")


def main() -> int:
    """Read all of stdin, write the converted HTML to stdout, and return the exit status."""
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(convert(data))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
