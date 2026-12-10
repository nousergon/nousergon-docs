"""Checks the README development/test section and badge constraints."""

import re
from pathlib import Path

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(
    encoding="utf-8"
)

SECTION_ORDER = [
    "What this repository is",
    "Why it exists",
    "How to run it",
    "How to test it",
    "Where to find deeper documentation",
]


def _section() -> str:
    match = re.search(
        r"^## Development and testing\n(.*?)(?=^## |\Z)", README, re.S | re.M
    )
    assert match, "missing '## Development and testing' section"
    return match.group(1)


def test_development_section_order():
    body = _section()
    positions = [body.find(f"### {title}") for title in SECTION_ORDER]
    assert all(p >= 0 for p in positions), positions
    assert positions == sorted(positions)


def test_suite_command_named():
    assert "python -m pytest scripts/ -q" in _section()


def test_license_badge_generated():
    assert "img.shields.io/github/license/" in README


def test_crucible_wordmark_retained():
    assert "# Crucible" in README
    assert "Part_of-Crucible" in README


def test_static_badges_carry_no_metrics():
    for url in re.findall(r"https://img\.shields\.io/badge/([^)\s?]+)", README):
        assert not re.search(r"\d", url), url
        assert not re.search(r"phase", url, re.I), url
