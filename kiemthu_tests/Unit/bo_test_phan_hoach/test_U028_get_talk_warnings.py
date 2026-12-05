# U028 (get_talk_warnings) — Bộ test Phân hoạch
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
