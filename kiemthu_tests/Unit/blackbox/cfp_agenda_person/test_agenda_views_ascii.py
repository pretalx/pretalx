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


def test_U039_BB_01():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert lines[0] == f"  \033[1m{'Talk':<16}\033[0m  "
    assert lines[1] == " " * 20
    assert lines[2] == f"  \033[33m{'Alice':<12}\033[0m  \033[38;5;246men\033[0m  "
    assert lines[3:] == [" " * 20, " " * 20]


def test_U039_BB_02():
    lines = list(
        talk_card(
            _talk(
                title="Alpha beta gamma delta epsilon zeta eta theta",
                speakers="ABCDEFGHIJKLMNOPQ",
                locale="en",
                duration=35,
            ),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16
    assert "ABCDEFGHIJKLMNO…" in lines[4]
    assert "en" in lines[5]


def test_U039_BB_03():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=60), 20))
    assert len(lines) == 12
    assert "Alice" in lines[3]
    assert lines[4] == " " * 20
    assert "en" in lines[5]


def test_U039_BB_04():
    lines = list(talk_card(_talk(title=None, description="Lunch", duration=30), 20))
    assert len(lines) == 6
    assert lines[0] == " " * 20
    assert lines[1] == f"  \033[1m{'Lunch':<16}\033[0m  "
    assert lines[2:] == [" " * 20] * 4


def test_U039_BB_05():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=5), 20))
    assert len(lines) == 2
    assert "Talk" in lines[0]
    assert "Alice" in lines[1] and "en" in lines[1]


def test_U039_BB_06():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=30), 20))
    assert len(lines) == 6
    assert "Alice" in lines[3]
    assert "en" in lines[4]


def test_U039_BB_07():
    lines = list(talk_card(_talk(title="A" * 16, duration=30), 20))
    assert "A" * 16 in lines[1]
    assert "…" not in lines[1]


def test_U039_BB_08():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKL", duration=25), 20))
    assert "ABCDEFGHIJKL" in lines[2]
    assert "…" not in lines[2]


def test_U039_BB_09():
    lines = list(talk_card(_talk(title="Talk", speakers="Alice", locale="en", duration=25), 20))
    assert len(lines) == 5
    assert "Talk" in lines[0]
    assert "Alice" in lines[2] and "en" in lines[2]


def test_U039_BB_10():
    lines = list(
        talk_card(
            _talk(title="Alpha beta gamma delta epsilon zeta eta theta", speakers="Alice", duration=35),
            20,
        )
    )
    assert len(lines) == 7
    assert "…" in lines[2]
    assert len(lines[2].replace("\033[1m", "").replace("\033[0m", "").strip()) <= 16


def test_U039_BB_11():
    lines = list(talk_card(_talk(title="A" * 8 + " " + "B" * 8, duration=30), 20))
    assert "AAAAAAAA BBBBBB…" in lines[1]


def test_U039_BB_12():
    lines = list(talk_card(_talk(speakers="ABCDEFGHIJKLM", duration=25), 20))
    assert "ABCDEFGHIJK…" in lines[2]


@pytest.mark.parametrize(
    "kwargs, expected",
    [
        (dict(start1=None, start2="t", end1=None, end2=None, run1="t", run2=None, fill_char="-"), ["├"]),
        (dict(start1=None, start2=None, end1="t", end2=None, run1=None, run2="t", fill_char="-"), ["┤"]),
        (dict(start1="t", start2="t", end1=None, end2=None, run1=None, run2=None, fill_char="-"), ["┬"]),
        (dict(start1=None, start2=None, end1=None, end2=None, run1="t", run2=None, fill_char="-"), ["│"]),
        (dict(start1=None, start2=None, end1=None, end2=None, run1=None, run2=None, fill_char=" "), [" "]),
        (dict(start1="t", start2=None, end1=None, end2=None, run1=None, run2=None, fill_char="-"), ["┐"]),
        (dict(start1="t", start2="t", end1="t", end2="t", run1=None, run2=None, fill_char="-"), ["┼"]),
        (dict(start1=None, start2=None, end1="t", end2="t", run1=None, run2=None, fill_char="-"), ["┴"]),
        (dict(start1="t", start2="t", end1=None, end2="t", run1=None, run2=None, fill_char="-"), ["┼"]),
    ],
    ids=[f"U101-BB-0{i}" for i in range(1, 10)],
)
def test_get_line_parts(kwargs, expected):
    assert get_line_parts(**kwargs) == expected


def test_U059_BB_01():
    t = SimpleNamespace(pk=1)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(dt_val, True, {"A": t}, {"A": None}, {"A": None}, ["A"], 4, {})
    assert res == "10:00 --┌────┐"


def test_U059_BB_02():
    t1, t2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        False,
        {"A": None, "B": None},
        {"A": t1, "B": t2},
        {"A": None, "B": None},
        ["A", "B"],
        4,
        {1: iter(["xxxx"]), 2: iter(["yyyy"])},
    )
    assert res == "        │xxxx│yyyy│"


def test_U059_BB_03():
    t2 = SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        True,
        {"A": None, "B": t2},
        {"A": None, "B": None},
        {"A": None, "B": None},
        ["A", "B"],
        4,
        {},
    )
    assert res == "10:00 -------┌────┐"


def test_U059_BB_04():
    t1 = SimpleNamespace(pk=1)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        False,
        {"A": None, "B": None},
        {"A": None, "B": None},
        {"A": t1, "B": None},
        ["A", "B"],
        4,
        {},
    )
    assert res == "        └────┘     "


def test_U059_BB_05():
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    with pytest.raises(IndexError):
        draw_dt_line(dt_val, True, {}, {}, {}, [], 4, {})


def test_U059_BB_06():
    t2 = SimpleNamespace(pk=2)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    with pytest.raises(StopIteration):
        draw_dt_line(
            dt_val,
            False,
            {"A": None, "B": None},
            {"A": None, "B": t2},
            {"A": None, "B": None},
            ["A", "B"],
            4,
            {2: iter([])},
        )


def test_U059_BB_07():
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(dt_val, False, {"A": None}, {"A": None}, {"A": None}, ["A"], 4, {})
    assert res == " " * 14


def test_U059_BB_08():
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    with pytest.raises(IndexError):
        draw_dt_line(dt_val, False, {}, {}, {}, [], 4, {})


def test_U059_BB_09():
    t1 = SimpleNamespace(pk=1)
    dt_val = dt.datetime(2026, 1, 1, 10, 0)
    res = draw_dt_line(
        dt_val,
        False,
        {"A": None, "B": None},
        {"A": t1, "B": None},
        {"A": None, "B": None},
        ["A", "B"],
        4,
        {1: iter(["xxxx"])},
    )
    assert res == "        │xxxx│     "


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


def test_U020_BB_06():
    assert draw_grid_for_day({"rooms": [{"name": "A", "talks": []}]}) is None


def test_U020_BB_07():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 0), duration=5)
    day = {
        "first_start": dt.datetime(2026, 1, 1, 10, 0),
        "last_end": dt.datetime(2026, 1, 1, 10, 0),
        "rooms": [{"name": "A", "talks": [t1]}],
    }
    lines = draw_grid_for_day(day, col_width=20).splitlines()
    assert len(lines) == 2
    assert lines[1].startswith("10:00 --")


def test_U020_BB_08():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    lines = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}]}, col_width=20).splitlines()
    assert lines[0] == "        | " + "A".ljust(18)
    assert len(lines) == 8
    assert lines[1].startswith("10:00 --")
    assert lines[7].startswith("10:30 --")
    assert all(line.startswith(" " * 8) for line in lines[2:7])


def test_U020_BB_09():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), duration=30)
    t2 = _talk(pk=2, start=dt.datetime(2026, 1, 1, 10, 15), end=dt.datetime(2026, 1, 1, 10, 45), duration=30)
    lines = draw_grid_for_day(
        {"rooms": [{"name": "A", "talks": [t1]}, {"name": "B", "talks": [t2]}]},
        col_width=20,
    ).splitlines()
    assert " | " in lines[0]
    assert "A" in lines[0] and "B" in lines[0]
    assert len(lines) == 11


def test_U020_BB_10():
    t1 = _talk(pk=1, start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 5), duration=5)
    lines = draw_grid_for_day({"rooms": [{"name": "A", "talks": [t1]}]}, col_width=20).splitlines()
    assert len(lines) == 3
    assert lines[1].startswith("10:00 --")
    assert lines[2].startswith(" " * 8)


def test_U312_BB_01():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    res = draw_ascii_schedule(data, output_format="list")
    assert "* \033[33m10:00\033[0m Talk, Alice (en); in A" in res


def test_U312_BB_02():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    res = draw_ascii_schedule(data)
    assert "        | A" in res


def test_U312_BB_03():
    t1 = _talk(pk=1, title="Talk", speakers="Alice", locale="en", start=dt.datetime(2026, 1, 1, 10, 0), end=dt.datetime(2026, 1, 1, 10, 30), room="A")
    data = [{"start": dt.date(2026, 1, 1), "rooms": [{"name": "A", "talks": [t1]}]}]
    assert draw_ascii_schedule(data, output_format="xyz") == draw_ascii_schedule(data)
