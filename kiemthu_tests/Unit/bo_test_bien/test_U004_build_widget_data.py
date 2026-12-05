# U004 (build_widget_data) — Bộ test Biên & Cận biên


import datetime as dt


from zoneinfo import ZoneInfo


import pytest


from pretalx.schedule.enums import SlotType


from pretalx.schedule.interfaces.widget import build_widget_data


from pretalx.schedule.models import TalkSlot


from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    RoomFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TagFactory,
    TalkSlotFactory,
    TrackFactory,
)


BERLIN = ZoneInfo("Europe/Berlin")


def B(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=BERLIN)


def _event(signup, do_not_record, avatar):
    event = EventFactory(
        timezone="Europe/Berlin",
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 12),
        feature_flags={"attendee_signup": signup},
    )
    event.cfp.fields["do_not_record"] = {"visibility": "optional" if do_not_record else "do_not_ask"}
    event.cfp.fields["avatar"] = {"visibility": "optional" if avatar else "do_not_ask"}
    event.cfp.save()
    return event


def _slot(schedule, room, start, submission=None, **kwargs):
    return TalkSlotFactory(
        schedule=schedule, submission=submission, room=room,
        start=start, end=start + dt.timedelta(hours=1) if start else None, **kwargs,
    )


def _sub(event, speakers=(), tags=(), **kwargs):
    sub = SubmissionFactory(event=event, state="confirmed", **kwargs)
    for sp in speakers:
        sub.speakers.add(sp)
    for tag in tags:
        sub.tags.add(tag)
    return sub


@pytest.mark.django_db
@pytest.mark.parametrize('updated, expected', [((12, 0, 0), True), ((11, 59, 59), False), ((12, 0, 1), True)], ids=['U004-BB-04', 'U004-BB-05', 'U004-BB-06'])
def test_widget_filter_updated(updated, expected):
    event = _event(signup=False, do_not_record=False, avatar=False)
    sch = ScheduleFactory(event=event, version="v1")
    talk = _slot(sch, RoomFactory(event=event), B(10), _sub(event))
    TalkSlot.objects.filter(pk=talk.pk).update(
        updated=dt.datetime(2026, 6, 1, *updated, tzinfo=dt.UTC)
    )
    res = build_widget_data(sch, filter_updated=dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC))
    assert (talk.pk in [t["id"] for t in res["talks"]]) is expected
