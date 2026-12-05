# U056 (calculate_schedule_changes) — Bộ test Biên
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
def test_U056_BB_06():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    assert calculate_schedule_changes(v2) == {
        "count": 0,
        "action": "update",
        "new_talks": [],
        "canceled_talks": [],
        "moved_talks": [],
    }
