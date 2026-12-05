# U005 (_deserialize_changes) — Bộ test Biên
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
def test_U005_BB_11(django_assert_num_queries):
    event = EventFactory()
    payload = {"count": 0, "action": "update", "new_talks": [], "canceled_talks": [], "moved_talks": []}
    with django_assert_num_queries(0):
        res = _deserialize_changes(payload, event)
    assert res == payload
