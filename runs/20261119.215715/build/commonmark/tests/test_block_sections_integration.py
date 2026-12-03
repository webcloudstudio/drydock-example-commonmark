"""Integration gate: complete block-level corpus sections run against `./commonmark`.

Each test runs the supplied conformance runner scoped to one anchored section
selector. The runner's exit status is the verdict. A second read-back step
parses the runner's JSON test dump to prove the selector owns examples, so a
selector that matches nothing cannot pass vacuously.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
RUNNER = APP_ROOT / "sources" / "spec_tests.py"
SPEC = APP_ROOT / "sources" / "spec.txt"
LAUNCHER = APP_ROOT / "commonmark"

BLOCK_SECTION_SELECTORS = [
    "^Tabs$",
    "^Thematic breaks$",
    "^ATX headings$",
    "^Setext headings$",
    "^Indented code blocks$",
    "^Fenced code blocks$",
    "^HTML blocks$",
    "^Link reference definitions$",
    "^Paragraphs$",
    "^Blank lines$",
    "^Block quotes$",
    "^List items$",
    "^Lists$",
]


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


@pytest.mark.parametrize("selector", BLOCK_SECTION_SELECTORS)
def test_block_section_selector_owns_examples(selector):
    examples = dump_examples(selector)
    assert len(examples) > 0
    assert all(example["section"] for example in examples)


@pytest.mark.parametrize("selector", BLOCK_SECTION_SELECTORS)
def test_block_section_passes_completely(selector):
    result = run_runner("--pattern", selector)
    assert result.returncode == 0, result.stdout + result.stderr


def test_all_block_sections_together_pass():
    result = run_runner("--pattern", "^(" + "|".join(s[1:-1] for s in BLOCK_SECTION_SELECTORS) + ")$")
    assert result.returncode == 0, result.stdout + result.stderr
