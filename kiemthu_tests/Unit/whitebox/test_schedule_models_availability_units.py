import datetime as dt
from types import SimpleNamespace

import pytest

from pretalx.schedule.models.availability import Availability

pytestmark = pytest.mark.unit


def _make_avail(start_hour, end_hour):
    start = dt.datetime(2025, 5, 1, start_hour, 0, tzinfo=dt.timezone.utc)
    end = dt.datetime(2025, 5, 1, end_hour, 0, tzinfo=dt.timezone.utc)

    def overlaps(other, strict=True):
        return start <= other.end and end >= other.start

    def merge_with(other):
        return _make_avail(min(start_hour, other.start.hour), max(end_hour, other.end.hour))

    return SimpleNamespace(
        start=start,
        end=end,
        overlaps=overlaps,
        merge_with=merge_with,
    )


def test_availability_union_empty_list():
    assert Availability.union([]) == []


def test_availability_union_single_item():
    a1 = _make_avail(9, 10)
    assert Availability.union([a1]) == [a1]


def test_availability_union_merges_overlapping_and_keeps_disjoint():
    a_late = _make_avail(14, 16)
    a_overlap = _make_avail(10, 12)
    a_early = _make_avail(9, 11)

    result = Availability.union([a_late, a_overlap, a_early])

    assert len(result) == 2
    assert (result[0].start.hour, result[0].end.hour) == (9, 12)
    assert (result[1].start.hour, result[1].end.hour) == (14, 16)
