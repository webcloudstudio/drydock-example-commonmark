"""Integration gate: complete inline-level corpus sections run against `./commonmark`.

Each test runs the supplied conformance runner scoped to one anchored section
selector. The runner's exit status is the verdict. A second read-back step
parses the runner's JSON test dump to prove the selector owns examples, so a
selector that matches nothing cannot pass vacuously.

The entity checks act on the launcher through stdin and stdout, then read the
rendered paragraphs back and compare them with the standard library table.
"""

import html
import html.entities
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
RUNNER = APP_ROOT / "sources" / "spec_tests.py"
SPEC = APP_ROOT / "sources" / "spec.txt"
LAUNCHER = APP_ROOT / "commonmark"

INLINE_SECTION_SELECTORS = [
    "^Precedence$",
    "^Inlines$",
    "^Backslash escapes$",
    "^Entity and numeric character references$",
    "^Code spans$",
    "^Emphasis and strong emphasis$",
    "^Links$",
    "^Images$",
    "^Autolinks$",
    "^Raw HTML$",
    "^Hard line breaks$",
    "^Soft line breaks$",
    "^Textual content$",
    "^Setext headings$",
]

NAMED_ENTITIES = {
    name: value
    for name, value in html.entities.html5.items()
    if name.endswith(";")
}


def run_runner(*extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [
            sys.executable,
            str(RUNNER),
            "--program",
            str(LAUNCHER),
            "--spec",
            str(SPEC),
            *extra,
        ],
        cwd=str(APP_ROOT),
        capture_output=True,
        text=True,
        timeout=600,
        check=False,
    )


def dump_examples(selector: str) -> list:
    result = subprocess.run(
        [sys.executable, str(RUNNER), "--spec", str(SPEC), "--pattern", selector, "--dump-tests"],
        cwd=str(APP_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0
    return json.loads(result.stdout)


def render(markdown: str) -> str:
    result = subprocess.run(
        [str(LAUNCHER)],
        input=markdown.encode("utf-8"),
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout.decode("utf-8")


@pytest.mark.parametrize("selector", INLINE_SECTION_SELECTORS)
def test_inline_section_selector_owns_examples(selector):
    examples = dump_examples(selector)
    assert len(examples) > 0
    assert all(example["section"] for example in examples)


def test_section_selector_matching_nothing_owns_no_examples():
    assert dump_examples("^No such corpus section$") == []


@pytest.mark.parametrize("selector", INLINE_SECTION_SELECTORS)
def test_inline_section_passes_completely(selector):
    result = run_runner("--pattern", selector)
    assert result.returncode == 0, result.stdout + result.stderr


def test_all_inline_sections_together_pass():
    result = run_runner("--pattern", "^(" + "|".join(s[1:-1] for s in INLINE_SECTION_SELECTORS) + ")$")
    assert result.returncode == 0, result.stdout + result.stderr


def test_every_named_entity_table_entry_is_present():
    assert len(NAMED_ENTITIES) > 0


def test_all_named_entities_render_as_decoded_characters():
    names = sorted(NAMED_ENTITIES)
    source = "\n\n".join("&" + name for name in names) + "\n"
    stdout = render(source)

    bodies = re.findall(r"<p>(.*?)</p>", stdout, re.S)
    assert len(bodies) == len(names)

    mismatches = [
        (name, NAMED_ENTITIES[name], body)
        for name, body in zip(names, bodies)
        if html.unescape(body) != NAMED_ENTITIES[name]
    ]
    assert mismatches == []


def test_named_entity_output_escapes_markup_characters():
    names = sorted(NAMED_ENTITIES)
    source = "\n\n".join("&" + name for name in names) + "\n"
    bodies = re.findall(r"<p>(.*?)</p>", render(source), re.S)

    for body in bodies:
        assert "<" not in body
        assert ">" not in body
        assert '"' not in body
        assert re.search(r"&(?!amp;|lt;|gt;|quot;)", body) is None


@pytest.mark.parametrize(
    ("entity", "expected"),
    [
        ("&amp;", "<p>&amp;</p>\n"),
        ("&lt;", "<p>&lt;</p>\n"),
        ("&gt;", "<p>&gt;</p>\n"),
        ("&quot;", "<p>&quot;</p>\n"),
    ],
)
def test_markup_entities_stay_escaped_in_output(entity, expected):
    assert render(entity + "\n") == expected
