import datetime as dt

import pytest
from django.utils import timezone

from pretalx.schedule.domain.changelog import build_changelog
from pretalx.submission.models import SubmissionStates
from tests.factories import (
    EventFactory,
    RoomFactory,
    ScheduleFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


def _make_versions(event, count, with_slot=True):
    room = RoomFactory(event=event)
    now = timezone.now()
    versions = []
    for i in range(1, count + 1):
        sch = ScheduleFactory(
            event=event,
            version=f"v{i}",
            published=now - dt.timedelta(hours=count - i),
        )
        if with_slot:
            TalkSlotFactory(
                schedule=sch,
                room=room,
                start=event.datetime_from + dt.timedelta(hours=i),
                is_visible=True,
                submission=SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED),
            )
        versions.append(sch)
    return versions


@pytest.mark.django_db
def test_U048_BB_01():
    event = EventFactory()
    v1, v2, v3 = _make_versions(event, 3)
    res = build_changelog(event, limit=None)
    assert res == [v3, v2, v1]
    assert res[0].previous_schedule == v2
    assert res[1].previous_schedule == v1
    assert res[2].previous_schedule is None
    assert all(len(s.scheduled_talks) == 1 for s in res)


@pytest.mark.django_db
def test_U048_BB_02():
    event = EventFactory()
    room = RoomFactory(event=event)
    v1 = ScheduleFactory(event=event, version="v1", published=timezone.now())
    sub = SubmissionFactory(event=event, state=SubmissionStates.WITHDRAWN)
    slot = TalkSlotFactory(
        schedule=v1, room=room, start=event.datetime_from, is_visible=True, submission=sub
    )
    res = build_changelog(event, limit=None)
    assert res[0].scheduled_talks == [slot]
    assert res[0].scheduled_talks[0].submission.event is event
    assert res[0].scheduled_talks[0].room == room
    assert res[0].scheduled_talks[0].schedule == v1


@pytest.mark.django_db
@pytest.mark.parametrize(
    "bad_kwargs",
    [
        {"room": None},
        {"start": None},
        {"is_visible": False},
        {"submission": None},
    ],
    ids=["U048-BB-03", "U048-BB-04", "U048-BB-05", "U048-BB-06"],
)
def test_build_changelog_filters_invalid_slots(bad_kwargs):
    event = EventFactory()
    room = RoomFactory(event=event)
    v1 = ScheduleFactory(event=event, version="v1", published=timezone.now())
    s1 = TalkSlotFactory(
        schedule=v1,
        room=room,
        start=event.datetime_from,
        is_visible=True,
        submission=SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED),
    )
    defaults = {
        "schedule": v1,
        "room": room,
        "start": event.datetime_from + dt.timedelta(hours=1),
        "is_visible": True,
        "submission": SubmissionFactory(event=event, state=SubmissionStates.CONFIRMED),
    }
    defaults.update(bad_kwargs)
    TalkSlotFactory(**defaults)
    res = build_changelog(event, limit=None)
    assert res[0].scheduled_talks == [s1]


@pytest.mark.django_db
def test_U048_BB_07():
    event = EventFactory()
    assert build_changelog(event) == []


@pytest.mark.django_db
def test_U048_BB_08():
    event = EventFactory()
    _v1, v2, v3 = _make_versions(event, 3)
    res = build_changelog(event, limit=1)
    assert res == [v3]
    assert res[0].previous_schedule == v2


@pytest.mark.django_db
def test_U048_BB_09():
    event = EventFactory()
    v1, v2, v3 = _make_versions(event, 3)
    res = build_changelog(event, limit=3)
    assert res == [v3, v2, v1]
    assert res[2].previous_schedule is None


@pytest.mark.django_db
def test_U048_BB_10():
    event = EventFactory()
    (v1,) = _make_versions(event, 1, with_slot=False)
    res = build_changelog(event, limit=None)
    assert res == [v1]
    assert res[0].scheduled_talks == []
    assert res[0].previous_schedule is None


@pytest.mark.django_db
def test_U048_BB_11():
    event = EventFactory()
    v1, v2, v3 = _make_versions(event, 3)
    res = build_changelog(event, limit=2)
    assert res == [v3, v2]
    assert res[1].previous_schedule == v1


@pytest.mark.django_db
def test_U048_BB_12():
    event = EventFactory()
    v1, v2, v3 = _make_versions(event, 3)
    assert build_changelog(event, limit=4) == [v3, v2, v1]


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: limit=0 bị coi như không giới hạn", strict=True)
def test_U048_BB_13():
    event = EventFactory()
    _make_versions(event, 3)
    assert build_changelog(event, limit=0) == []
