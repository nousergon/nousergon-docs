"""Guard the README baseline for this repository.

The README is what the baseline sweep grades (RB-2.2, RB-3.1 and RB-5.1): it
must explain what the repository is, why it exists, how to run it and how to
test it, name the suite command, and keep its badge block honest.

These tests read the README as text -- no network, no API calls -- so they run
in the same plain `pytest` invocation as the rest of `scripts/`.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

README = Path(__file__).resolve().parents[1] / "README.md"

SUITE_COMMAND = "python -m pytest scripts/ -q"

# Shields-style badges render their message from the URL path
# (`/badge/<label>-<message>-<color>`). A hand-set badge with a number, a
# version or a metric name in that message goes stale the moment the number
# moves, so only non-metric wordmarks are allowed.
STATIC_BADGE = re.compile(r"https://img\.shields\.io/badge/([^)\s]*)")


@pytest.fixture(scope="module")
def readme() -> str:
    return README.read_text(encoding="utf-8")


def test_development_section_exists(readme: str) -> None:
    assert re.search(r"^##+\s+Development", readme, re.MULTILINE), (
        "README.md needs a development/test section"
    )


def test_development_section_covers_the_five_questions_in_order(readme: str) -> None:
    headings = [
        "What this is",
        "Why it exists",
        "How to run it",
        "How to test it",
        "Deeper documentation",
    ]
    positions = []
    for heading in headings:
        match = re.search(
            rf"^###+\s+{re.escape(heading)}", readme, re.MULTILINE | re.IGNORECASE
        )
        assert match, f"README.md is missing the '{heading}' subsection"
        positions.append(match.start())
    assert positions == sorted(positions), (
        "the README development section must cover, in order: "
        + ", ".join(headings)
    )


def test_readme_names_the_suite_command(readme: str) -> None:
    assert SUITE_COMMAND in readme, (
        f"README.md must name the suite command: {SUITE_COMMAND}"
    )


def test_readme_uses_generated_license_badge(readme: str) -> None:
    assert "img.shields.io/github/license/nousergon/nousergon-docs" in readme, (
        "the license badge must be the GitHub-generated one, not a hand-set badge"
    )
    for message in STATIC_BADGE.findall(readme):
        assert not message.lower().startswith("license"), (
            f"hand-set license badge {message!r} must use the generated source"
        )


def test_readme_keeps_the_crucible_wordmark(readme: str) -> None:
    assert "img.shields.io/badge/Part_of-Crucible" in readme, (
        "the non-metric Crucible wordmark badge must stay"
    )


def test_readme_has_no_hand_set_phase_badge(readme: str) -> None:
    for line in readme.splitlines():
        assert "img.shields.io/badge/Phase" not in line, (
            "the hand-set Phase 2 badge must be replaced by a generated source"
        )


def test_static_badges_carry_no_metric(readme: str) -> None:
    metric_words = re.compile(
        r"\d|\bversion\b|\bcoverage\b|\bpercent\b|\bscore\b",
        re.IGNORECASE,
    )
    for message in STATIC_BADGE.findall(readme):
        # The trailing dash-separated segment is the colour; everything before
        # it is the label/message text that must stay non-numeric.
        parts = [part for part in message.split("-") if part]
        assert len(parts) >= 2, f"static badge {message!r} has no message"
        text = "-".join(parts[:-1])
        assert not metric_words.search(text), (
            f"static badge {message!r} carries a number, version or metric name"
        )
