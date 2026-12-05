# U272 (Command.build_room) — Bộ test Hộp trắng (C2)
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import create_test_event as cmd_mod


pytestmark = pytest.mark.unit

def _make_command(monkeypatch, *, color_name="DarkBlue", random_digit=3):
    cmd = cmd_mod.Command()
    cmd.event = SimpleNamespace(
        cfp=SimpleNamespace(deadline=datetime(2025, 6, 1, 12, 0, tzinfo=timezone.utc)),
        submission_types=None,
    )
    cmd.fake = SimpleNamespace(
        color_name=lambda: color_name,
        random_digit=lambda: random_digit,
        random_int=lambda min, max: min,
        date_time_between_dates=lambda datetime_start, datetime_end: datetime_start,
    )
    return cmd


def test_build_room_splits_camel_case_color_and_creates_room(monkeypatch):
    created = []
    monkeypatch.setattr(
        cmd_mod.Room.objects,
        "create",
        lambda **kwargs: created.append(kwargs) or SimpleNamespace(**kwargs),
    )
    cmd = _make_command(monkeypatch, color_name="DarkBlue2", random_digit=4)

    room = cmd.build_room()

    assert room.name == "Dark Blue2 Room"
    assert room.position == 4
    assert room.event is cmd.event
    assert len(created) == 1
