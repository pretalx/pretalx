# U101 (get_line_parts) — Bộ test Hộp trắng (C2)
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
