# U020 (draw_grid_for_day) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.agenda.views.ascii import (
    draw_ascii_schedule,
    draw_dt_line,
    draw_grid_for_day,
    get_line_parts,
    talk_card,
)


def _talk(pk=1, title="Talk", speakers="Alice", locale="en", duration=30, start=None, end=None, room="A", description=""):
    sub = SimpleNamespace(title=title, display_speaker_names=speakers, content_locale=locale) if title is not None else None
    return SimpleNamespace(
        pk=pk,
        submission=sub,
        description=description,
        duration=duration,
        start=start,
        local_end=end,
        room=SimpleNamespace(name=room),
    )


def test_U020_BB_01():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    res = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}]}, col_width=20)
    lines = res.splitlines()
    assert lines[0] == "        | " + "A".ljust(18)
    assert len(lines) == 8
    assert lines[1].startswith("10:00 --")


def test_U020_BB_02():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    day = {
        "first_start": dt.datetime(2026, 1, 1, 9, 0),
        "last_end": dt.datetime(2026, 1, 1, 11, 0),
        "rooms": [{"name": "A", "talks": [t1]}],
    }
    lines = draw_grid_for_day(day, col_width=20).splitlines()
    assert len(lines) == 26
    assert lines[2].startswith("        ")


def test_U020_BB_03():
    assert draw_grid_for_day({"rooms": [{"name": "A", "talks": []}]}) is None


@pytest.mark.xfail(
    reason="NGHI LỖI: KeyError 'talks' vì dòng talks_by_room dùng r['talks'] trong khi talk_list dùng room.get('talks', [])",
    strict=True,
)
def test_U020_BB_04():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    res = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}, {"name": "B"}]})
    assert res is not None


@pytest.mark.xfail(
    reason="NGHI LỖI: talks_by_room ghi đè theo tên, talk của phòng đầu bị mất khỏi lưới",
    strict=True,
)
def test_U020_BB_05():
    t1 = _talk(pk=1, title="FirstTalk", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    t2 = _talk(pk=2, title="SecondTalk", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    res = draw_grid_for_day({"rooms": [{"name": "Hall\x00", "talks": [t1]}, {"name": "Hall", "talks": [t2]}]})
    assert "FirstTalk" in res and "SecondTalk" in res
