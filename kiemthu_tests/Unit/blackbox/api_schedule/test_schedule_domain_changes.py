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


def test_U081_BB_04():
    data = {"count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": []}
    assert _serialize_changes(data) == data


def test_U081_BB_05():
    slot5 = SimpleNamespace(id=5, submission=SimpleNamespace(code="ABC"))
    res = _serialize_changes(
        {"count": 1, "action": "update", "new_talks": [slot5], "canceled_talks": [], "moved_talks": []}
    )
    assert res["new_talks"] == [{"id": 5, "submission_code": "ABC"}]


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


@pytest.mark.django_db
def test_U005_BB_11(django_assert_num_queries):
    event = EventFactory()
    payload = {"count": 0, "action": "update", "new_talks": [], "canceled_talks": [], "moved_talks": []}
    with django_assert_num_queries(0):
        res = _deserialize_changes(payload, event)
    assert res == payload


@pytest.mark.django_db
def test_U005_BB_12():
    event = EventFactory()
    sub = SubmissionFactory(event=event, code="ABC")
    s1 = TalkSlotFactory(id=5, schedule=event.wip_schedule, submission=sub)
    res = _deserialize_changes(
        {
            "count": 1,
            "action": "update",
            "new_talks": [{"id": 5, "submission_code": "ABC"}],
            "canceled_talks": [],
            "moved_talks": [],
        },
        event,
    )
    assert res["new_talks"] == [s1]
    assert res["canceled_talks"] == []
    assert res["moved_talks"] == []


def _t(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=BERLIN)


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


@pytest.mark.django_db
def test_U056_BB_07():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    sub_b = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    TalkSlotFactory(schedule=v1, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    TalkSlotFactory(schedule=v2, submission=sub_a, room=r1, start=_t(10), is_visible=True)
    sb_new = TalkSlotFactory(schedule=v2, submission=sub_b, room=r1, start=_t(12), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["new_talks"] == [sb_new]
    assert res["count"] == 1


@pytest.mark.django_db
def test_U056_BB_08():
    event = EventFactory(timezone="Europe/Berlin")
    r1 = RoomFactory(event=event)
    sub_b = SubmissionFactory(event=event, state="confirmed")
    sub_c = SubmissionFactory(event=event, state="confirmed")
    v1 = ScheduleFactory(event=event, version="v1")
    v2 = ScheduleFactory(event=event, version="v2")
    sb = TalkSlotFactory(schedule=v1, submission=sub_b, room=r1, start=_t(12), is_visible=True)
    sc = TalkSlotFactory(schedule=v2, submission=sub_c, room=r1, start=_t(14), is_visible=True)
    res = calculate_schedule_changes(v2)
    assert res["count"] == 2
    assert res["new_talks"] == [sc]
    assert res["canceled_talks"] == [sb]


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
