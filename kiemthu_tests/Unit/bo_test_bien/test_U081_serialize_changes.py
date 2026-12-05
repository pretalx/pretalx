# U081 (_serialize_changes) — Bộ test Biên & Cận biên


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


def test_U081_BB_04():
    data = {"count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": []}
    assert _serialize_changes(data) == data


def test_U081_BB_05():
    slot5 = SimpleNamespace(id=5, submission=SimpleNamespace(code="ABC"))
    res = _serialize_changes(
        {"count": 1, "action": "update", "new_talks": [slot5], "canceled_talks": [], "moved_talks": []}
    )
    assert res["new_talks"] == [{"id": 5, "submission_code": "ABC"}]
