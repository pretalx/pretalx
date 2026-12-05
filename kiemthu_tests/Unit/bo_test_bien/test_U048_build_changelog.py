# U048 (build_changelog) — Bộ test Biên & Cận biên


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
