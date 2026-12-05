# U043 (FrabJsonExporter._get_data) — Bộ test Phân hoạch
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
def test_U043_BB_01():
    event = _event(slug="conf")
    _set_avatar_field(event, "optional")
    room = RoomFactory(event=event, name="Hall", description="Main hall")
    pic = ProfilePictureFactory(avatar="avatars/a.png")
    speaker = SpeakerFactory(event=event, profile_picture=pic)
    track = TrackFactory(event=event, name="Web")
    schedule, sub, slot = _frab_talk(
        event, room, speaker, image="submissions/img.png", track=track
    )
    ResourceFactory(submission=sub, link="https://x.org", description="Slides", is_public=True)
    data = FrabJsonExporter(schedule)._get_data()
    conf = data["conference"]
    assert data["version"] == "v1"
    assert (conf["acronym"], conf["start"], conf["end"], conf["daysCount"]) == (
        "conf", "2026-06-10", "2026-06-12", 3,
    )
    assert conf["timeslot_duration"] == "00:05"
    assert conf["time_zone_name"] == "Europe/Berlin"
    assert len(conf["days"]) == 3
    assert conf["rooms"][0]["description"] == "Main hall"
    talk = _only_talk(data)
    assert talk["date"] == "2026-06-10T10:00:00+02:00"
    assert talk["start"] == "10:00"
    assert talk["room"] == "Hall"
    assert talk["slug"] == slot.frab_slug
    assert talk["logo"] == sub.urls.image.full() and talk["logo"].startswith("http")
    assert talk["track"] == "Web"
    person = talk["persons"][0]
    assert person["avatar"] == pic.get_avatar_url(event=event)
    assert person["public_name"] == person["name"]
    assert talk["links"] == [{"title": "Slides", "url": "https://x.org", "type": "related"}]


@pytest.mark.django_db
def test_U043_BB_02():
    event = _event()
    _set_avatar_field(event, "do_not_ask")
    room = RoomFactory(event=event, name="Hall", description="")
    pic = ProfilePictureFactory(avatar="avatars/a.png")
    speaker = SpeakerFactory(event=event, profile_picture=pic)
    schedule, sub, _slot_obj = _frab_talk(event, room, speaker, track=None)
    res = ResourceFactory(
        submission=sub, link=None, resource="resources/a.pdf", description="Paper", is_public=True
    )
    data = FrabJsonExporter(schedule)._get_data()
    assert data["conference"]["rooms"][0]["description"] is None
    talk = _only_talk(data)
    assert talk["logo"] is None
    assert talk["track"] is None
    assert talk["type"] == str(sub.submission_type.name)
    assert talk["persons"][0]["avatar"] is None
    assert talk["attachments"] == [
        {"title": "Paper", "url": res.resource.url, "type": "related"}
    ]
    assert talk["links"] == []


@pytest.mark.django_db
def test_U043_BB_03():
    event = _event()
    _set_avatar_field(event, "optional")
    speaker = SpeakerFactory(event=event)
    schedule, _sub, _s = _frab_talk(event, RoomFactory(event=event), speaker)
    assert _only_talk(FrabJsonExporter(schedule)._get_data())["persons"][0]["avatar"] is None
