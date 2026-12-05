# U081 (_serialize_changes) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import pytest
from pretalx.schedule.domain.changes import (
    _deserialize_changes,
    _handle_submission_move,
    _serialize_changes,
    calculate_schedule_changes,
)
from tests.factories import (
    EventFactory,
    RoomFactory,
    ScheduleFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


PLUS2 = dt.timezone(dt.timedelta(hours=2))

BERLIN = ZoneInfo("Europe/Berlin")

def _t(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=BERLIN)

def _fake_slot(sub, room, start):
    return SimpleNamespace(
        submission=sub,
        submission_id=sub.pk,
        room=room,
        room_id=room.pk,
        start=start,
        local_start=start,
    )


def test_U081_BB_01():
    slot5 = SimpleNamespace(id=5, submission=SimpleNamespace(code="ABC"))
    moved = {
        "submission": SimpleNamespace(code="ABC"),
        "old_start": dt.datetime(2026, 6, 10, 10, 0, tzinfo=PLUS2),
        "new_start": dt.datetime(2026, 6, 10, 11, 0, tzinfo=PLUS2),
        "old_room": SimpleNamespace(pk=1),
        "new_room": SimpleNamespace(pk=2),
        "new_info": "Floor 2",
        "new_slot": SimpleNamespace(id=9),
    }
    res = _serialize_changes(
        {"count": 2, "action": "update", "new_talks": [slot5], "canceled_talks": [], "moved_talks": [moved]}
    )
    assert res == {
        "count": 2,
        "action": "update",
        "new_talks": [{"id": 5, "submission_code": "ABC"}],
        "canceled_talks": [],
        "moved_talks": [
            {
                "submission_code": "ABC",
                "old_start": "2026-06-10T10:00:00+02:00",
                "new_start": "2026-06-10T11:00:00+02:00",
                "old_room": 1,
                "new_room": 2,
                "new_info": "Floor 2",
                "new_slot_id": 9,
            }
        ],
    }


def test_U081_BB_02():
    slot7 = SimpleNamespace(id=7, submission=None)
    moved = {
        "submission": None,
        "old_start": None,
        "new_start": None,
        "old_room": None,
        "new_room": None,
        "new_info": "",
        "new_slot": None,
    }
    res = _serialize_changes(
        {"count": 2, "action": "update", "new_talks": [], "canceled_talks": [slot7], "moved_talks": [moved]}
    )
    assert res["canceled_talks"] == [{"id": 7, "submission_code": None}]
    assert res["moved_talks"] == [
        {
            "submission_code": None,
            "old_start": None,
            "new_start": None,
            "old_room": None,
            "new_room": None,
            "new_info": "",
            "new_slot_id": None,
        }
    ]


def test_U081_BB_03():
    with pytest.raises(KeyError, match="count"):
        _serialize_changes({"action": "update", "new_talks": [], "canceled_talks": [], "moved_talks": []})
