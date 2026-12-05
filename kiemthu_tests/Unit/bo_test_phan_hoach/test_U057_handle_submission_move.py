# U057 (_handle_submission_move) — Bộ test Phân hoạch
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


def test_U057_BB_01():
    sub_s = SimpleNamespace(pk=1)
    sub_t = SimpleNamespace(pk=2)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    r2 = SimpleNamespace(pk=20, speaker_info="R2")
    s1, s2, s3 = _fake_slot(sub_s, r1, _t(9)), _fake_slot(sub_s, r1, _t(11)), _fake_slot(sub_s, r1, _t(13))
    s_new = _fake_slot(sub_s, r2, _t(15))
    t_old = _fake_slot(sub_t, r1, _t(8))
    t_new = _fake_slot(sub_t, r2, _t(16))
    new, canceled, moved = _handle_submission_move(
        sub_s, {1: s1, 2: s2, 3: s3, 4: t_old}, {1: s_new, 2: t_new}
    )
    assert new == []
    assert canceled == [s1, s2]
    assert len(moved) == 1 and moved[0]["new_slot"] is s_new


def test_U057_BB_02():
    sub_s = SimpleNamespace(pk=1)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    r2 = SimpleNamespace(pk=20, speaker_info="R2")
    s_old = _fake_slot(sub_s, r1, _t(9))
    n1, n2, n3 = _fake_slot(sub_s, r2, _t(10)), _fake_slot(sub_s, r2, _t(12)), _fake_slot(sub_s, r2, _t(14))
    new, canceled, moved = _handle_submission_move(sub_s, {1: s_old}, {1: n1, 2: n2, 3: n3})
    assert new == [n1, n2]
    assert canceled == []
    assert len(moved) == 1 and moved[0]["new_slot"] is n3


def test_U057_BB_03():
    sub_s = SimpleNamespace(pk=1)
    r1 = SimpleNamespace(pk=10, speaker_info="R1")
    s1 = _fake_slot(sub_s, r1, _t(10))
    assert _handle_submission_move(sub_s, {1: s1}, {1: _fake_slot(sub_s, r1, _t(10))}) == ([], [], [])
