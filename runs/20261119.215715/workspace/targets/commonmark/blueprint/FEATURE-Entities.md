---
drydock_blueprint_id: 2d94e79b-9823-4623-adfe-8ea0f87d7dda
drydock_core_id: 2d94e79b-9823-4623-adfe-8ea0f87d7dda
---
# FEATURE: Entities

| Field       | Value |
|-------------|-------|
| Version     | 20261119 V1 |
| Description | Named, decimal and hexadecimal character reference decoding using the standard library HTML5 entity table. |
| Depends On  | FEATURE-Cli.md |
| Provides    | entity_decoding |
| Phase       | 1 |

## Purpose

Provide `commonmark_core.entities`. The helpers are tested directly here because rendering the full `Entity and numeric character references` section needs the inline parser. A later integration story runs those examples through the executable.

## Interface

- `entities.decode_entity_at(text: str, pos: int) -> tuple[str, int] | None`. If a valid reference starts at `text[pos]`, it returns `(replacement, end_index)`, where `end_index` is the index just past the semicolon. Otherwise it returns `None`.
- `entities.unescape_entities(s: str) -> str`: replaces every valid reference in `s`, for destinations, titles and info strings.

## Behavior

- Named references are `&` + name + `;`, where `name;` is a key of Python's `html.entities.html5`. This includes entities that map to multiple code points. No Markdown library is used.
- References without a trailing semicolon, unknown names, and malformed forms stay literal.
- Decimal references are `&#` plus 1-7 digits. Hexadecimal references are `&#x` or `&#X` plus 1-6 hex digits.
- Zero, surrogates (U+D800-U+DFFF), and values above U+10FFFF become U+FFFD.
- References are not recognised in code spans or code blocks. They never create structure.

## Programmatic Acceptance

=== AC entities-named-all ===
Intent: Every semicolon-terminated HTML5 entity name, including multi-code-point ones, decodes to its table value with the correct end index.

from html.entities import html5
from commonmark_core import entities

count = 0
for key, value in html5.items():
    if not key.endswith(";"):
        continue
    src = "&" + key
    text = "ab" + src + "cd"
    end = 2 + len(src)
    assert entities.decode_entity_at(text, 2) == (value, end), key
    count += 1
print(count, "entities checked")
assert count > 2000
=== END AC entities-named-all ===

=== AC entities-named-no-semicolon ===
Intent: Names without a trailing semicolon, and names not in the table, are not decoded.

from html.entities import html5
from commonmark_core import entities

for key in html5:
    if key.endswith(";"):
        continue
    text = "&" + key + " "
    assert entities.decode_entity_at(text, 0) is None, key
assert entities.decode_entity_at("&MadeUpEntity;", 0) is None
assert entities.decode_entity_at("&ThisIsNotDefined;", 0) is None
assert entities.decode_entity_at("&;", 0) is None
=== END AC entities-named-no-semicolon ===

=== AC entities-numeric-valid ===
Intent: Decimal and hexadecimal references with valid code points decode to the matching character, including uppercase X.

from commonmark_core import entities

for cp in (35, 1234, 992, 65, 1114111):
    src = "&#" + str(cp) + ";"
    assert entities.decode_entity_at(src, 0) == (chr(cp), len(src)), cp
for cp in (34, 3334, 3243):
    for marker in ("&#x", "&#X"):
        for digits in (format(cp, "x"), format(cp, "X")):
            src = marker + digits + ";"
            assert entities.decode_entity_at(src, 0) == (chr(cp), len(src)), src
=== END AC entities-numeric-valid ===

=== AC entities-numeric-invalid ===
Intent: Zero, surrogate and out-of-range code points become U+FFFD, while over-long or empty digit strings stay literal.

from commonmark_core import entities

replacement = chr(0xFFFD)
for cp in (0, 0xD800, 0xDFFF, 0x110000, 9999999):
    src = "&#" + str(cp) + ";"
    assert entities.decode_entity_at(src, 0) == (replacement, len(src)), cp
hexsrc = "&#x110000;"
assert entities.decode_entity_at(hexsrc, 0) == (replacement, len(hexsrc))
for bad in ("&#87654321;", "&#;", "&#x;", "&#x1234567;", "&#abcdef0;", "&x;", "&#35"):
    assert entities.decode_entity_at(bad, 0) is None, bad
=== END AC entities-numeric-invalid ===

=== AC entities-unescape-string ===
Intent: The string-level helper replaces valid references and leaves invalid ones untouched.

from html.entities import html5
from commonmark_core import entities

sep = " "
names = ("ouml;", "amp;", "ngE;")
src = sep.join("&" + n for n in names)
expected = sep.join(html5[n] for n in names)
assert entities.unescape_entities(src) == expected
invalid = "&copy &MadeUpEntity; &#; plain"
assert entities.unescape_entities(invalid) == invalid
=== END AC entities-unescape-string ===

## User Acceptance

- None.

## Guardrails

- No public Markdown implementation is used.
- The entity table comes from the Python standard library only. No network access.
- The `Entity and numeric character references` section examples that need inline parsing are gated by the inline integration story. No case is dropped.
- Staged assets under `sources/` are never modified.
