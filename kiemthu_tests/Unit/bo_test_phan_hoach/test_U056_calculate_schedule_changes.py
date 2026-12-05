# U056 (calculate_schedule_changes) — Bộ test Phân hoạch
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
def test_U056_BB_01():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    sub_b = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    sb_old = TalkSlotFactory(schedule=v1, submission=sub_b, room=r1, start=_t(12), is_visible=True)
    TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["canceled_talks"] == [sb_old]
    assert res["count"] == 1
    assert res["action"] == "update"


@pytest.mark.django_db
def test_U056_BB_02():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    r2 = RoomFactory(event=event, speaker_info={"en": "Floor 2"})
    sub_a = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    sa_new = TalkSlotFactory(schedule=v2, submission=sub_a, room=r2, start=_t(11), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["count"] == 1
    assert res["moved_talks"] == [
        {
            "submission": sub_a,
            "old_start": _t(10),
            "new_start": _t(11),
            "old_room": r1,
            "new_room": r2,
            "new_info": "Floor 2",
            "new_slot": sa_new,
        }
    ]


@pytest.mark.django_db
def test_U056_BB_03():
    event = EventFactory(timezone="Europe/Berlin")
    event.feature_flags["present_multiple_times"] = True
    event.save()
    r1 = RoomFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    s_14 = TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(14), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["new_talks"] == [s_14]
    assert res["moved_talks"] == []
    assert res["count"] == 1


@pytest.mark.django_db
def test_U056_BB_04():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    s_14_old = TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(14), is_visible=True)
    TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["canceled_talks"] == [s_14_old]
    assert res["count"] == 1


@pytest.mark.django_db
def test_U056_BB_05():
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1")
    assert calculate_schedule_changes(v1) == {
        "count": 0,
        "action": "create",
        "new_talks": [],
        "canceled_talks": [],
        "moved_talks": [],
    }
