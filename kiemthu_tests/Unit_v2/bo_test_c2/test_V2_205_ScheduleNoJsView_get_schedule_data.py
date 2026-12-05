from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleNoJsView


def _make_talk(title, start, room_pos, room_id):
    return SimpleNamespace(
        title=title,
        start=start,
        room=SimpleNamespace(position=room_pos, id=room_id),
    )


def test_c2_loop_zero_iterations(monkeypatch):
    """Phủ nhánh L287->L292 (vòng lặp 0 lần)."""
    sched = SimpleNamespace(version="1.0")
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=[])),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {"data": []}


def test_c2_loop_one_iteration(monkeypatch):
    """Phủ nhánh L287->L288 (lặp 1 lần) -> L287->L292."""
    sched = SimpleNamespace(version=None)
    t1 = _make_talk("t1", 10, 1, 1)
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(
            return_value=SimpleNamespace(
                data=[{"index": 1, "rooms": [{"talks": [t1]}]}]
            )
        ),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [{"index": 1, "talks": [t1]}]
    }


def test_c2_loop_two_iterations(monkeypatch):
    """Phủ nhánh L287->L288 (lặp 2 lần) -> L287->L292."""
    sched = SimpleNamespace(version="2.0")
    t1 = _make_talk("t1", 10, None, 2)
    t2 = _make_talk("t2", 5, 0, 1)
    raw = [
        {"index": 1, "rooms": [{"talks": [t1, t2]}]},
        {"index": 2, "rooms": []},
    ]
    monkeypatch.setattr(
        schedule_module,
        "ScheduleData",
        MagicMock(return_value=SimpleNamespace(data=raw)),
    )
    view = SimpleNamespace(get_object=MagicMock(return_value=sched))
    assert ScheduleNoJsView.get_schedule_data(view) == {
        "data": [
            {"index": 1, "talks": [t2, t1]},
            {"index": 2, "talks": []},
        ]
    }
