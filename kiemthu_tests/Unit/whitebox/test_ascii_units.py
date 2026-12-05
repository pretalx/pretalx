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
    ("start1", "start2", "end1", "end2", "run1", "run2", "expected"),
    (
        (False, True, False, False, True, False, "├"),
        (True, False, False, False, False, True, "┤"),
        (True, False, False, False, False, False, None),
        (False, False, False, False, True, False, UD),
        (False, False, False, False, False, False, "-"),
    ),
)
def test_get_line_parts_decision_branches(
    start1, start2, end1, end2, run1, run2, expected
):
    result = ascii_schedule.get_line_parts(
        start1, start2, end1, end2, run1, run2, fill_char="-"
    )

    if expected is None:
        assert result == [get_separator(False, False, True, False)]
    else:
        assert result == [expected]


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


@pytest.mark.parametrize(
    ("output_format", "expected"),
    (("list", "list output"), ("table", "grid output")),
)
def test_draw_ascii_schedule_selects_output_renderer(
    monkeypatch, output_format, expected
):
    calls = []

    def draw_list(data):
        calls.append(("list", data))
        return "list output"

    def draw_grid(data, col_width):
        calls.append(("grid", data, col_width))
        return "grid output"

    monkeypatch.setattr(ascii_schedule, "draw_schedule_list", draw_list)
    monkeypatch.setattr(ascii_schedule, "draw_schedule_grid", draw_grid)

    result = ascii_schedule.draw_ascii_schedule([], output_format=output_format)

    assert result == expected
    if output_format == "list":
        assert calls == [("list", [])]
    else:
        assert calls == [("grid", [], 20)]
