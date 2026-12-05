# U145 (_signup_capacity_warnings) — Bộ test Phân hoạch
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
