# U043 (FrabJsonExporter._get_data) — Bộ test Biên & Cận biên


import datetime as dt


from zoneinfo import ZoneInfo


import pytest


from django.db.models import Q


from pretalx.schedule.enums import SlotType


from pretalx.schedule.interfaces.exporters import FrabJsonExporter, ScheduleData


from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    ResourceFactory,
    RoomFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
    TrackFactory,
)


BERLIN = ZoneInfo("Europe/Berlin")


def B(day, h, m=0, s=0):
    return dt.datetime(2026, 6, day, h, m, s, tzinfo=BERLIN)


def _event(date_to=12, **kwargs):
    return EventFactory(
        timezone="Europe/Berlin",
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, date_to),
        **kwargs,
    )


def _slot(event, room, start, end=None, schedule=None, submission="new", **kwargs):
    if submission == "new":
        submission = SubmissionFactory(event=event, state="confirmed")
    return TalkSlotFactory(
        schedule=schedule or event.wip_schedule,
        submission=submission,
        room=room,
        start=start,
        end=end or (start + dt.timedelta(hours=1) if start else None),
        **kwargs,
    )


def _days(data):
    return [
        (day["index"], [(r["id"], [t.pk for t in r["talks"]]) for r in day["rooms"]])
        for day in data
    ]


def _day_index_of(data, slot):
    for day in data:
        for room in day["rooms"]:
            if slot in room["talks"]:
                return day["index"]
    return None


def _set_avatar_field(event, visibility):
    event.cfp.fields["avatar"] = {"visibility": visibility}
    event.cfp.save()


def _frab_talk(event, room, speaker, **sub_kwargs):
    schedule = ScheduleFactory(event=event, version="v1")
    sub = SubmissionFactory(event=event, state="confirmed", **sub_kwargs)
    sub.speakers.add(speaker)
    slot = _slot(event, room, B(10, 10), B(10, 10, 30), schedule=schedule, submission=sub)
    return schedule, sub, slot


def _only_talk(data):
    rooms = [r for day in data["conference"]["days"] for r in day["rooms"].values() if r]
    return rooms[0][0]


@pytest.mark.django_db
@pytest.mark.parametrize('date_to, count', [(10, 1), (11, 2)], ids=['U043-BB-04', 'U043-BB-05'])
def test_frab_json_empty_schedule(date_to, count):
    event = _event(date_to=date_to)
    schedule = ScheduleFactory(event=event, version="v1")
    conf = FrabJsonExporter(schedule)._get_data()["conference"]
    assert conf["daysCount"] == count
    assert len(conf["days"]) == count
    assert all(day["rooms"] == {} for day in conf["days"])
