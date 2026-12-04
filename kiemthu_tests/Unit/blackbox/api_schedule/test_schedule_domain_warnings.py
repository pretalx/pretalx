import datetime as dt

import pytest

from pretalx.schedule.domain.warnings import (
    _overlapping_pks,
    _signup_capacity_warnings,
    get_all_talk_warnings,
    get_talk_warnings,
)
from pretalx.schedule.models import Availability, TalkSlot
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)

ROOM_MSG = "Room “Hall” is not available at the scheduled time."


def T(h, m=0, s=0, day=10):
    return dt.datetime(2026, 6, day, h, m, s, tzinfo=dt.UTC)


def _event(signup=False, request_avail=True):
    event = EventFactory(
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 10),
        timezone="UTC",
        feature_flags={"attendee_signup": signup},
    )
    visibility = "optional" if request_avail else "do_not_ask"
    event.cfp.fields["availabilities"] = {"visibility": visibility}
    event.cfp.save()
    return event


def _room(event, capacity=None, avail=None):
    room = RoomFactory(event=event, name="Hall", capacity=capacity)
    if avail:
        Availability.objects.create(event=event, room=room, start=avail[0], end=avail[1])
    return room


def _speaker(event, name="Jane", avail=None):
    sp = SpeakerFactory(event=event, user__name=name)
    if avail:
        Availability.objects.create(event=event, person=sp, start=avail[0], end=avail[1])
    return sp


def _talk(event, room, start, end, speakers=(), **sub_kwargs):
    sub = SubmissionFactory(event=event, state="confirmed", **sub_kwargs)
    for sp in speakers:
        sub.speakers.add(sp)
    return TalkSlotFactory(
        schedule=event.wip_schedule, submission=sub, room=room, start=start, end=end
    )


def _types(warnings):
    return [w["type"] for w in warnings]


# ---------- get_talk_warnings (U028) ----------


@pytest.mark.django_db
def test_U028_BB_01():
    event = _event()
    room = _room(event, avail=(T(9), T(17)))
    jane = _speaker(event, avail=(T(9), T(18)))
    talk = _talk(event, room, T(10), T(11), speakers=[jane])
    assert get_talk_warnings(event.wip_schedule, talk, with_speakers=True) == []


@pytest.mark.django_db
def test_U028_BB_02():
    event = _event()
    room = _room(event)
    jane = _speaker(event, avail=(T(12), T(18)))
    talk = _talk(event, room, T(10), T(11), speakers=[jane])
    res = get_talk_warnings(
        event.wip_schedule,
        talk,
        with_speakers=True,
        room_avails=[],
        room_overlap_ids={talk.pk},
        speaker_overlaps_by_talk={talk.pk: {jane.pk}},
    )
    assert [(w["type"], str(w["message"])) for w in res] == [
        ("room_overlap", "Another session in the same room overlaps with this one."),
        ("speaker", "Jane is not available at the scheduled time."),
        ("speaker", "Jane is scheduled for another session at the same time."),
    ]
    assert res[1]["speaker"] == {"name": "Jane", "code": jane.code}


@pytest.mark.django_db
def test_U028_BB_03():
    event = _event()
    room = _room(event, avail=(T(12), T(17)))
    jane = _speaker(event)
    talk = _talk(event, room, T(10), T(11), speakers=[jane])
    res = get_talk_warnings(
        event.wip_schedule,
        talk,
        room_avails=[Availability(start=T(12), end=T(17))],
        room_overlap_ids=set(),
        speaker_overlaps_by_talk={},
    )
    assert res == [
        {"type": "room", "message": ROOM_MSG, "url": talk.submission.orga_urls.base}
    ]


@pytest.mark.django_db
def test_U028_BB_04():
    event = _event()
    room = _room(event, avail=(T(9), T(17)))
    jane = _speaker(event, avail=(T(12), T(18)))
    talk = _talk(event, room, T(10), T(11), speakers=[jane])
    res = get_talk_warnings(
        event.wip_schedule,
        talk,
        with_speakers=False,
        room_avails=[Availability(start=T(9), end=T(17))],
        room_overlap_ids=set(),
        speaker_overlaps_by_talk={},
    )
    assert res == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "missing", ["start", "submission", "room"], ids=["U028-BB-05", "U028-BB-06", "U028-BB-07"]
)
def test_get_talk_warnings_incomplete(missing):
    event = _event()
    room = _room(event)
    kwargs = {"schedule": event.wip_schedule, "room": room, "start": T(10), "end": T(11)}
    kwargs["submission"] = SubmissionFactory(event=event)
    if missing == "start":
        kwargs["start"] = kwargs["end"] = None
    kwargs[missing] = None
    talk = TalkSlotFactory(**kwargs)
    assert get_talk_warnings(event.wip_schedule, talk) == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "start, end, expect_room",
    [((16, 0), (17, 0), False), ((16, 1), (17, 1), True), ((15, 59), (16, 59), False)],
    ids=["U028-BB-08", "U028-BB-10", "U028-BB-11"],
)
def test_get_talk_warnings_room_availability_boundary(start, end, expect_room):
    event = _event()
    room = _room(event, avail=(T(9), T(17)))
    talk = _talk(event, room, T(*start), T(*end))
    res = get_talk_warnings(event.wip_schedule, talk, room_avails=None)
    room_warnings = [w for w in res if w["type"] == "room"]
    if expect_room:
        assert room_warnings == [
            {"type": "room", "message": ROOM_MSG, "url": talk.submission.orga_urls.base}
        ]
    else:
        assert room_warnings == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "other_end, expect_overlap",
    [((10, 0, 0), False), ((10, 0, 1), True)],
    ids=["U028-BB-09", "U028-BB-12"],
)
def test_get_talk_warnings_room_overlap_boundary(other_end, expect_overlap):
    event = _event()
    room = _room(event)
    _talk(event, room, T(9), T(*other_end))
    talk = _talk(event, room, T(10), T(11))
    res = get_talk_warnings(event.wip_schedule, talk, room_overlap_ids=None)
    assert ("room_overlap" in _types(res)) is expect_overlap


# ---------- _signup_capacity_warnings (U145) ----------


def _signup_talk(flag=True, room_cap=10, cap=50, required=True, with_room=True):
    event = _event(signup=flag)
    room = _room(event, capacity=room_cap) if with_room else None
    return _talk(
        event,
        room,
        T(10),
        T(11),
        attendee_signup_required=required,
        attendee_signup_capacity=cap,
    )


@pytest.mark.django_db
def test_U145_BB_01():
    talk = _signup_talk()
    assert _types(_signup_capacity_warnings(talk)) == ["signup_room_too_small"]


@pytest.mark.django_db
def test_U145_BB_02():
    talk = _signup_talk(room_cap=60, required=None)
    talk._annotated_requires_signup = True
    assert _signup_capacity_warnings(talk) == []


@pytest.mark.django_db
@pytest.mark.parametrize(
    "kwargs",
    [
        {"flag": False},
        {"with_room": False},
        {"room_cap": 0},
        {"cap": None},
    ],
    ids=["U145-BB-03", "U145-BB-04", "U145-BB-05", "U145-BB-07"],
)
def test_signup_capacity_no_warning(kwargs):
    talk = _signup_talk(**kwargs)
    assert _signup_capacity_warnings(talk) == []


@pytest.mark.django_db
def test_U145_BB_06():
    talk = _signup_talk(required=True)
    talk._annotated_requires_signup = False
    assert _signup_capacity_warnings(talk) == []


@pytest.mark.django_db
@pytest.mark.parametrize("room_cap", [50, 51], ids=["U145-BB-08", "U145-BB-09"])
def test_signup_capacity_boundary_ok(room_cap):
    talk = _signup_talk(room_cap=room_cap)
    talk._annotated_requires_signup = True
    assert _signup_capacity_warnings(talk) == []


@pytest.mark.django_db
def test_U145_BB_10():
    talk = _signup_talk(room_cap=49)
    talk._annotated_requires_signup = True
    assert _signup_capacity_warnings(talk) == [
        {
            "type": "signup_room_too_small",
            "message": "Room “Hall” has less space (49) than the session’s signup capacity (50).",
            "url": talk.submission.orga_urls.base,
        }
    ]


# ---------- get_all_talk_warnings (U100) ----------


def _set_updated(slot, when):
    TalkSlot.objects.filter(pk=slot.pk).update(updated=when)


def _result(res):
    return {talk.pk: _types(ws) for talk, ws in res.items()}


@pytest.mark.django_db
def test_U100_BB_01():
    event = _event(signup=True, request_avail=True)
    room = _room(event, capacity=10)
    x = _speaker(event, name="X", avail=(T(12), T(18)))
    t1 = _talk(
        event, room, T(10), T(11), speakers=[x],
        attendee_signup_required=True, attendee_signup_capacity=20,
    )
    TalkSlotFactory(
        schedule=event.wip_schedule, submission=None, room=room, start=T(10, 30), end=T(11)
    )
    res = get_all_talk_warnings(event.wip_schedule, filter_updated=None)
    assert [t.pk for t in res] == [t1.pk]
    warnings = next(iter(res.values()))
    types = _types(warnings)
    assert "signup_room_too_small" in types and "room_overlap" in types
    assert "X is not available at the scheduled time." in [str(w["message"]) for w in warnings]


@pytest.mark.django_db
def test_U100_BB_02():
    event = _event(signup=False, request_avail=False)
    room = _room(event, capacity=1)
    sp = _speaker(event, avail=(T(12), T(18)))
    t1 = _talk(event, room, T(10), T(11), speakers=[sp], attendee_signup_required=True, attendee_signup_capacity=20)
    t2 = _talk(event, room, T(10, 30), T(11, 30))
    _set_updated(t1, dt.datetime(2026, 6, 1, 12, 0, 5, tzinfo=dt.UTC))
    _set_updated(t2, dt.datetime(2026, 5, 1, tzinfo=dt.UTC))
    res = get_all_talk_warnings(
        event.wip_schedule, filter_updated=dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)
    )
    assert _result(res) == {t1.pk: ["room_overlap"]}


@pytest.mark.django_db
def test_U100_BB_03():
    event = _event()
    assert get_all_talk_warnings(event.wip_schedule) == {}


@pytest.mark.django_db
def test_U100_BB_05():
    event = _event()
    room = _room(event, avail=(T(9), T(17)))
    sp = _speaker(event, avail=(T(9), T(17)))
    _talk(event, room, T(10), T(11), speakers=[sp])
    assert get_all_talk_warnings(event.wip_schedule) == {}


@pytest.mark.django_db
def test_U100_BB_06():
    event = _event()
    room = _room(event)
    t1 = _talk(event, room, T(10), T(11))
    t2 = _talk(event, room, T(10, 30), T(11, 30))
    res = _result(get_all_talk_warnings(event.wip_schedule, filter_updated=None))
    assert "room_overlap" in res[t1.pk] and "room_overlap" in res[t2.pk]


@pytest.mark.django_db
@pytest.mark.parametrize(
    "t1_updated, expect_t1",
    [((12, 0, 0), True), ((11, 59, 59), False), ((12, 0, 1), True)],
    ids=["U100-BB-04", "U100-BB-07", "U100-BB-08"],
)
def test_get_all_talk_warnings_filter_updated(t1_updated, expect_t1):
    event = _event()
    room = _room(event)
    t1 = _talk(event, room, T(10), T(11))
    t2 = _talk(event, room, T(10, 30), T(11, 30))
    _set_updated(t1, dt.datetime(2026, 6, 1, *t1_updated, tzinfo=dt.UTC))
    _set_updated(t2, dt.datetime(2026, 5, 1, tzinfo=dt.UTC))
    res = _result(
        get_all_talk_warnings(
            event.wip_schedule, filter_updated=dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)
        )
    )
    assert t2.pk not in res
    if expect_t1:
        assert "room_overlap" in res[t1.pk]
    else:
        assert t1.pk not in res


# ---------- _overlapping_pks (U082) ----------


@pytest.mark.parametrize(
    "entries, subset, expected",
    [
        ([(1, 10, 13), (2, 11, 14), (3, 12, 15)], None, [1, 2, 1, 3, 2, 3]),
        ([(1, 10, 13), (2, 11, 14), (3, 12, 15)], {1}, [1]),
        ([(1, 10, 11), (3, 12, 13)], {3}, []),
        ([(1, 10, 12), (2, 11, 13)], set(), []),
        ([(1, 10, 12), (1, 11, 13)], {1}, []),
        ([], None, []),
        ([(1, T(10), T(12)), (2, T(12), T(13))], None, []),
        ([(1, T(10), T(12))], None, []),
        ([(1, T(10), T(12)), (2, T(11, 59, 59), T(13))], None, [1, 2]),
        ([(1, T(10), T(12)), (2, T(12, 0, 1), T(13))], None, []),
    ],
    ids=[f"U082-BB-{i:02d}" for i in range(1, 11)],
)
def test_overlapping_pks(entries, subset, expected):
    assert list(_overlapping_pks(entries, subset)) == expected
