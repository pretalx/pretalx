# U175 (build_slot_vevent) — Bộ test Phân hoạch
import datetime as dt
from zoneinfo import ZoneInfo
import icalendar
import pytest
from freezegun import freeze_time
from pretalx.schedule.domain.ical import build_slot_vevent
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


@pytest.mark.django_db
def test_U175_BB_01():
    event = EventFactory(slug="conf", timezone="Europe/Berlin")
    sp = SpeakerFactory(event=event)
    sp.user.name = "Jane"
    sp.user.save()
    sub = SubmissionFactory(event=event, code="ABC", title="Talk", abstract="Abs")
    sub.speakers.add(sp)
    room = RoomFactory(event=event, name="Hall")
    start = dt.datetime(2026, 6, 10, 10, 0, tzinfo=ZoneInfo("Europe/Berlin"))
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub, room=room, start=start, end=start + dt.timedelta(hours=1))
    cal = icalendar.Calendar()
    t0 = dt.datetime(2026, 6, 1, 0, 0, tzinfo=ZoneInfo("UTC"))
    build_slot_vevent(slot, cal, creation_time=t0, netloc="example.org")
    assert len(cal.subcomponents) == 1
    ev = cal.subcomponents[0]
    assert str(ev["summary"]) == "Talk - Jane"
    assert ev["dtstamp"].dt == t0
    assert str(ev["location"]) == "Hall"
    assert str(ev["uid"]) == "pretalx-conf-ABC@example.org"
    assert ev["dtstart"].dt == slot.local_start
    assert ev["dtend"].dt == slot.local_end
    assert str(ev["description"]) == "Abs"
    assert str(ev["url"]) == sub.urls.public.full()


@pytest.mark.django_db
@freeze_time("2026-06-01 00:00:00+00:00")
def test_U175_BB_02(mocker):
    event = EventFactory(slug="conf", timezone="Europe/Berlin")
    event.feature_flags["present_multiple_times"] = True
    event.save()
    sp = SpeakerFactory(event=event)
    sp.user.name = "Jane"
    sp.user.save()
    sub = SubmissionFactory(event=event, code="ABC", title="Tal\x07k", abstract="Abs")
    sub.speakers.add(sp)
    room = RoomFactory(event=event, name="Ha\x00ll")
    start = dt.datetime(2026, 6, 10, 10, 0, tzinfo=ZoneInfo("Europe/Berlin"))
    TalkSlotFactory(schedule=event.wip_schedule, submission=sub, room=room, start=start, end=start + dt.timedelta(hours=1))
    slot2 = TalkSlotFactory(schedule=event.wip_schedule, submission=sub, room=room, start=start + dt.timedelta(hours=2), end=start + dt.timedelta(hours=3))
    mocker.patch("pretalx.schedule.domain.ical.get_netloc", return_value="pretalx.example")
    cal = icalendar.Calendar()
    build_slot_vevent(slot2, cal)
    ev = cal.subcomponents[0]
    assert ev["dtstamp"].dt == dt.datetime(2026, 6, 1, 0, 0, tzinfo=ZoneInfo("UTC"))
    assert str(ev["uid"]) == "pretalx-conf-ABC-1@pretalx.example"
    assert str(ev["summary"]) == "Talk - Jane"
    assert str(ev["location"]) == "Hall"


@pytest.mark.django_db
@pytest.mark.parametrize(
    "case",
    [
        "no_start",
        pytest.param(
            "no_end",
            marks=pytest.mark.xfail(
                reason="NGHI LỖI: real_end gây TypeError khi end=None và duration=None thay vì trả None",
                raises=TypeError,
                strict=True,
            ),
        ),
        "no_room",
        "no_submission",
    ],
    ids=["U175-BB-03", "U175-BB-04", "U175-BB-05", "U175-BB-06"],
)
def test_build_slot_vevent_incomplete(case):
    event = EventFactory()
    sub = SubmissionFactory(event=event, duration=None)
    room = RoomFactory(event=event)
    start = dt.datetime(2026, 6, 10, 10, 0, tzinfo=ZoneInfo("UTC"))
    kwargs = {"schedule": event.wip_schedule, "submission": sub, "room": room, "start": start, "end": start + dt.timedelta(hours=1)}
    if case == "no_start":
        kwargs["start"] = None
    elif case == "no_end":
        kwargs["end"] = None
    elif case == "no_room":
        kwargs["room"] = None
    elif case == "no_submission":
        kwargs["submission"] = None
    slot = TalkSlotFactory(**kwargs)
    if case == "no_end":
        slot.submission.submission_type.default_duration = None  # in-memory only
    cal = icalendar.Calendar()
    assert build_slot_vevent(slot, cal) is None
    assert len(cal.subcomponents) == 0
