# U020 (draw_grid_for_day) — Bộ test Hộp trắng (C2)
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


def test_draw_grid_for_day_returns_none_without_talks():
    assert ascii_schedule.draw_grid_for_day({"rooms": [{"name": "Room", "talks": []}]}) is None


def test_draw_grid_for_day_renders_talk_schedule():
    start = datetime(2025, 1, 1, 10, 0)
    talk = _talk(duration=15)
    talk.start = start
    talk.local_end = datetime(2025, 1, 1, 10, 15)
    day = {"rooms": [{"name": "Room", "talks": [talk]}]}

    result = ascii_schedule.draw_grid_for_day(day, col_width=12)

    assert "Room" in result
    assert "10:00" in result
    assert "Talk" in result
