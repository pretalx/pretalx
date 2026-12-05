# U028 (get_talk_warnings) — Bộ test Biên & Cận biên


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
@pytest.mark.parametrize('start, end, expect_room', [((16, 0), (17, 0), False), ((16, 1), (17, 1), True), ((15, 59), (16, 59), False)], ids=['U028-BB-08', 'U028-BB-10', 'U028-BB-11'])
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
@pytest.mark.parametrize('other_end, expect_overlap', [((10, 0, 0), False), ((10, 0, 1), True)], ids=['U028-BB-09', 'U028-BB-12'])
def test_get_talk_warnings_room_overlap_boundary(other_end, expect_overlap):
    event = _event()
    room = _room(event)
    _talk(event, room, T(9), T(*other_end))
    talk = _talk(event, room, T(10), T(11))
    res = get_talk_warnings(event.wip_schedule, talk, room_overlap_ids=None)
    assert ("room_overlap" in _types(res)) is expect_overlap
