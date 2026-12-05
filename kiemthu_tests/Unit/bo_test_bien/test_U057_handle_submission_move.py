# U057 (_handle_submission_move) — Bộ test Biên & Cận biên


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


def test_U057_BB_04():
    sub_s = SimpleNamespace(pk=1)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    r2 = SimpleNamespace(pk=20, speaker_info="R2")
    s_new = _fake_slot(sub_s, r2, _t(10))
    new, canceled, moved = _handle_submission_move(
        sub_s, {1: _fake_slot(sub_s, r1, _t(10))}, {1: s_new}
    )
    assert new == [] and canceled == []
    assert moved == [
        {
            "submission": sub_s,
            "old_room": r1,
            "new_room": r2,
            "old_start": _t(10),
            "new_start": _t(10),
            "new_info": "R2",
            "new_slot": s_new,
        }
    ]


def test_U057_BB_05():
    sub_s = SimpleNamespace(pk=1)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    s10 = _fake_slot(sub_s, r1, _t(10))
    s12 = _fake_slot(sub_s, r1, _t(12))
    new, canceled, moved = _handle_submission_move(
        sub_s, {1: s10, 2: s12}, {1: _fake_slot(sub_s, r1, _t(10))}
    )
    assert new == [] and canceled == [s12] and moved == []


def test_U057_BB_06():
    sub_s = SimpleNamespace(pk=1)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    r2 = SimpleNamespace(pk=20, speaker_info="R2")
    s14 = _fake_slot(sub_s, r2, _t(14))
    new, canceled, moved = _handle_submission_move(
        sub_s, {1: _fake_slot(sub_s, r1, _t(10))}, {1: _fake_slot(sub_s, r1, _t(10)), 2: s14}
    )
    assert new == [s14] and canceled == [] and moved == []
