import datetime as dt

import pytest

from tests.factories import EventFactory, ScheduleFactory

T1 = dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)
T2 = dt.datetime(2026, 6, 2, 12, 0, tzinfo=dt.UTC)
SEC = dt.timedelta(seconds=1)


@pytest.mark.django_db
def test_U387_BB_01():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1", published=T1)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert event.wip_schedule.previous_schedule == v2


@pytest.mark.django_db
def test_U387_BB_02():
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=T1)
    event.wip_schedule  # noqa: B018 -- ensure WIP exists
    assert v1.previous_schedule is None


@pytest.mark.django_db
@pytest.mark.parametrize(
    "v1_published, expected_v1",
    [(T2, False), (T2 - SEC, True), (T2 + SEC, False)],
    ids=["U387-BB-03", "U387-BB-04", "U387-BB-05"],
)
def test_previous_schedule_boundary(v1_published, expected_v1):
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=v1_published)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert v2.previous_schedule == (v1 if expected_v1 else None)
