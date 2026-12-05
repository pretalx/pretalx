# U387 (Schedule.previous_schedule) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.schedule.models.schedule import Schedule


pytestmark = pytest.mark.unit

class _DummyScheduleQuery:
    def __init__(self, result):
        self._result = result
        self.calls = []

    def exclude(self, **kwargs):
        self.calls.append(("exclude", kwargs))
        return self

    def filter(self, **kwargs):
        self.calls.append(("filter", kwargs))
        return self

    def order_by(self, *fields):
        self.calls.append(("order_by", fields))
        return self

    def first(self):
        return self._result


def test_previous_schedule_with_published_filters_earlier():
    published = dt.datetime(2025, 5, 1, 12, 0, tzinfo=dt.timezone.utc)
    prev = SimpleNamespace(pk=1)
    query = _DummyScheduleQuery(result=prev)
    schedule = SimpleNamespace(
        pk=2,
        published=published,
        event=SimpleNamespace(schedules=query),
    )

    result = Schedule.previous_schedule.func(schedule)

    assert result is prev
    assert query.calls == [
        ("exclude", {"pk": 2}),
        ("filter", {"published__lt": published}),
        ("order_by", ("-published",)),
    ]


def test_previous_schedule_without_published_skips_published_filter():
    prev = SimpleNamespace(pk=1)
    query = _DummyScheduleQuery(result=prev)
    schedule = SimpleNamespace(
        pk=3,
        published=None,
        event=SimpleNamespace(schedules=query),
    )

    result = Schedule.previous_schedule.func(schedule)

    assert result is prev
    assert query.calls == [
        ("exclude", {"pk": 3}),
        ("order_by", ("-published",)),
    ]
