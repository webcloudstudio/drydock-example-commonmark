<!-- Compacted from ARCHITECTURE.md sha256=f97253ec294c409d0fbe0b25a659863bd8c1576ad1d87ff136bb7300aed6b120 on 2026-11-19 by drydock build agent -->

Project: uv application (`package = false`), Python >=3.11, standard library only at runtime; dev dependency `pytest`; `pyproject.toml` + `uv.lock`; `.venv` via `uv venv`; `test_command: pytest -q` (tests/, pythonpath ".").
Entry: root executable `./commonmark` (POSIX sh; cds to its dir, prepends `.venv/bin` when present, `exec python3 -m commonmark_core`).
Package `commonmark_core`:
- `markdown_to_html(text: str) -> str` (pipeline: `split_lines(normalize_input(text))` -> `parse_blocks` -> `render_html`)
- `__main__.main() -> int`, `convert(bytes) -> bytes` (UTF-8 decode with errors="replace"; output UTF-8)
- `preprocess.normalize_input(str) -> str` (U+0000 -> U+FFFD); `preprocess.split_lines(str) -> list[str]` (LF, CR, CRLF; no trailing empty line)
- `blocks.Block(type, children, parent, is_open, raw_text, attrs)`; `blocks.Document(Block)` adds `refmap: dict[str, tuple[str, str]]`; `blocks.parse_blocks(lines: list[str]) -> Document` (pass-through)
- `inlines.Inline(type, text, children, attrs)`; `inlines.parse_inlines(text: str, refmap) -> list[Inline]` (pass-through)
- `render.render_html(Document) -> str` (pass-through, returns "")
- `textutil.escape_html(str) -> str` escapes & < > " only; `textutil.encode_url(str) -> str` percent-encodes outside safe set, keeps valid %XX, encodes lone %.
Obligations: no third-party runtime deps; no public Markdown implementation; `sources/` read-only.
