# U059 (draw_dt_line) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    ("is_tick", "starting", "running", "ending"),
    (
        (True, True, False, False),
        (False, False, True, False),
        (False, False, False, False),
    ),
)
def test_draw_dt_line_single_room_states(is_tick, starting, running, ending):
    room = "Room"
    talk = SimpleNamespace(pk=1)
    cards = {talk.pk: iter(["CARD"])}

    result = ascii_schedule.draw_dt_line(
        datetime(2025, 1, 1, 10, 0),
        is_tick,
        {room: talk if starting else None},
        {room: talk if running else None},
        {room: talk if ending else None},
        [room],
        4,
        cards,
    )

    assert result.startswith("10:00 --" if is_tick else " " * 8)
    if running:
        assert "CARD" in result
    if not starting and not running and not ending:
        assert result.endswith(" " * 5)


def test_draw_dt_line_handles_running_and_ending_events_in_other_rooms():
    rooms = ["First", "Second", "Third"]
    first_talk = SimpleNamespace(pk=1)
    second_talk = SimpleNamespace(pk=2)
    cards = {1: iter(["FIRST"]), 2: iter(["SECOND"])}

    result = ascii_schedule.draw_dt_line(
        datetime(2025, 1, 1, 10, 5),
        False,
        {"First": None, "Second": None, "Third": second_talk},
        {"First": first_talk, "Second": second_talk, "Third": None},
        {"First": None, "Second": None, "Third": None},
        rooms,
        4,
        cards,
    )

    assert "FIRST" in result
    assert "SECOND" in result


def test_draw_dt_line_fills_idle_middle_room():
    rooms = ["First", "Middle", "Last"]
    talk = SimpleNamespace(pk=1)

    result = ascii_schedule.draw_dt_line(
        datetime(2025, 1, 1, 10, 5),
        False,
        {room: None for room in rooms},
        {"First": talk, "Middle": None, "Last": None},
        {room: None for room in rooms},
        rooms,
        4,
        {talk.pk: iter(["CARD"])},
    )

    assert "CARD" in result
    assert " " * 4 in result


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
