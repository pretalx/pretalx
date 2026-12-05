# U039 (talk_card) — Bộ test Hộp trắng (C2)
from datetime import datetime
from types import SimpleNamespace
import pytest
from pretalx.agenda.views import ascii as ascii_schedule
from pretalx.common.text.console import UD, get_separator


pytestmark = pytest.mark.unit

def _talk(*, title="Talk", speaker_names="", locale="en", duration=20, pk=1):
    submission = SimpleNamespace(
        title=title,
        display_speaker_names=speaker_names,
        content_locale=locale,
    )
    return SimpleNamespace(
        submission=submission,
        description="Break",
        duration=duration,
        pk=pk,
    )


def test_talk_card_without_submission():
    talk = SimpleNamespace(
        submission=None, description="Coffee break", duration=10, pk=1
    )

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("Coffee" in line for line in lines)
    assert " " * 12 in lines


def test_talk_card_truncates_title_and_speaker():
    talk = _talk(
        title="One two three four five six seven eight nine ten",
        speaker_names="A very long speaker name",
        duration=60,
    )

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("…" in line for line in lines)
    assert any("en" in line for line in lines)
    assert lines[0] == " " * 12


def test_talk_card_joins_speaker_and_locale_when_card_is_short():
    talk = _talk(speaker_names="Alexandria", duration=20)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("Ale\u2026" in line for line in lines)
    assert any("en" in line for line in lines)


def test_talk_card_adds_spacing_on_tall_card_with_speaker():
    talk = _talk(speaker_names="Speaker", duration=60)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert lines.count(" " * 12) >= 2
    assert any("Speaker" in line for line in lines)


def test_talk_card_without_speaker_still_shows_locale():
    talk = _talk(speaker_names="", duration=20)

    lines = list(ascii_schedule.talk_card(talk, col_width=12))

    assert any("en" in line for line in lines)
