# U100 (get_all_talk_warnings) — Bộ test Phân hoạch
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
