# U005 (_deserialize_changes) — Bộ test Phân hoạch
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


@pytest.mark.django_db
def test_U005_BB_01():
    event = EventFactory()
    sub = SubmissionFactory(event=event, code="ABC")
    r1 = RoomFactory(event=event)
    r2 = RoomFactory(event=event)
    s1 = TalkSlotFactory(id=5, schedule=event.wip_schedule, submission=sub, room=r1)
    s9 = TalkSlotFactory(id=9, schedule=event.wip_schedule, submission=sub, room=r2)
    payload = {
        "count": 1,
        "action": "update",
        "new_talks": [{"id": 5, "submission_code": "ABC"}],
        "canceled_talks": [{"id": 5, "submission_code": "ABC"}],
        "moved_talks": [
            {
                "submission_code": "ABC",
                "old_start": "2026-06-10T10:00:00+02:00",
                "new_start": "2026-06-10T11:00:00+02:00",
                "old_room": r1.id,
                "new_room": r2.id,
                "new_info": "x",
                "new_slot_id": 9,
            }
        ],
    }
    res = _deserialize_changes(payload, event)
    assert res["new_talks"] == [s1]
    assert res["canceled_talks"] == [s1]
    assert hasattr(res["canceled_talks"][0].submission, "sorted_speakers")
    assert res["moved_talks"] == [
        {
            "submission": sub,
            "old_start": dt.datetime(2026, 6, 10, 10, 0, tzinfo=PLUS2),
            "new_start": dt.datetime(2026, 6, 10, 11, 0, tzinfo=PLUS2),
            "old_room": r1,
            "new_room": r2,
            "new_info": "x",
            "new_slot": s9,
        }
    ]


@pytest.mark.django_db
def test_U005_BB_02():
    event = EventFactory()
    sub = SubmissionFactory(event=event, code="ABC")
    s2 = TalkSlotFactory(id=6, schedule=event.wip_schedule, submission=None, room=None)
    payload = {
        "count": 1,
        "action": "update",
        "new_talks": [{"id": 6, "submission_code": None}],
        "canceled_talks": [],
        "moved_talks": [
            {"submission_code": "ABC", "old_start": None, "new_start": "", "new_info": "x", "new_slot_id": None}
        ],
    }
    res = _deserialize_changes(payload, event)
    assert res["new_talks"] == [s2]
    assert res["moved_talks"] == [
        {
            "submission": sub,
            "old_start": None,
            "new_start": None,
            "old_room": None,
            "new_room": None,
            "new_info": "x",
            "new_slot": None,
        }
    ]


@pytest.mark.django_db
def test_U005_BB_03():
    event = EventFactory()
    SubmissionFactory(event=event, code="ABC")
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [{"id": 999999, "submission_code": "ABC"}],
            "canceled_talks": [],
            "moved_talks": [],
        },
        event,
    )
    assert res["new_talks"] == []


@pytest.mark.django_db
def test_U005_BB_04():
    event = EventFactory()
    sub = SubmissionFactory(event=event, code="ABC")
    s1 = TalkSlotFactory(id=5, schedule=event.wip_schedule, submission=sub)
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [{"id": 5, "submission_code": "XYZ"}],
            "canceled_talks": [],
            "moved_talks": [],
        },
        event,
    )
    assert res["new_talks"] == [s1]
    assert res["new_talks"][0].submission == sub


@pytest.mark.django_db
@pytest.mark.parametrize("code", [None, "NOPE"], ids=["U005-BB-05", "U005-BB-06"])
def test_deserialize_changes_invalid_moved_code(code):
    event = EventFactory()
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [],
            "canceled_talks": [],
            "moved_talks": [
                {"submission_code": code, "old_start": None, "new_start": None, "new_info": "x", "new_slot_id": None}
            ],
        },
        event,
    )
    assert res["moved_talks"] == []


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: dùng item['new_info'] trong khi old_room/new_room dùng .get – không nhất quán với dữ liệu thiếu khóa",
    strict=True,
)
def test_U005_BB_07():
    event = EventFactory()
    SubmissionFactory(event=event, code="ABC")
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [],
            "canceled_talks": [],
            "moved_talks": [
                {"submission_code": "ABC", "old_start": None, "new_start": None, "new_slot_id": None}
            ],
        },
        event,
    )
    assert len(res["moved_talks"]) == 1


@pytest.mark.django_db
def test_U005_BB_08():
    event = EventFactory()
    other = EventFactory()
    SubmissionFactory(event=event, code="ABC")
    r9 = RoomFactory(event=other)
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [],
            "canceled_talks": [],
            "moved_talks": [
                {
                    "submission_code": "ABC",
                    "old_start": None,
                    "new_start": None,
                    "new_room": r9.id,
                    "new_info": "",
                    "new_slot_id": None,
                }
            ],
        },
        event,
    )
    assert res["moved_talks"][0]["new_room"] is None


@pytest.mark.django_db
def test_U005_BB_09():
    event = EventFactory()
    SubmissionFactory(event=event, code="ABC")
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [],
            "canceled_talks": [],
            "moved_talks": [
                {
                    "submission_code": "ABC",
                    "old_start": None,
                    "new_start": None,
                    "new_info": "",
                    "new_slot_id": 999999,
                }
            ],
        },
        event,
    )
    assert res["moved_talks"][0]["new_slot"] is None


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: TalkSlot.objects.filter(id__in=...) không giới hạn event",
    strict=True,
)
def test_U005_BB_10():
    event = EventFactory()
    other = EventFactory()
    TalkSlotFactory(id=77, schedule=other.wip_schedule, submission=None)
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [{"id": 77, "submission_code": None}],
            "canceled_talks": [],
            "moved_talks": [],
        },
        event,
    )
    assert res["new_talks"] == []
