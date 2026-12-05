# U100 (get_all_talk_warnings) — Bộ test Biên & Cận biên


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


def _set_updated(slot, when):
    TalkSlot.objects.filter(pk=slot.pk).update(updated=when)


def _result(res):
    return {talk.pk: _types(ws) for talk, ws in res.items()}


@pytest.mark.django_db
def test_U100_BB_03():
    event = _event()
    assert get_all_talk_warnings(event.wip_schedule) == {}


@pytest.mark.django_db
@pytest.mark.parametrize('t1_updated, expect_t1', [((12, 0, 0), True), ((11, 59, 59), False), ((12, 0, 1), True)], ids=['U100-BB-04', 'U100-BB-07', 'U100-BB-08'])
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
