import datetime as dt

import pytest

from pretalx.schedule.models import Availability


def _av(h1, m1, s1, h2, m2, s2):
    return Availability(
        start=dt.datetime(2026, 6, 10, h1, m1, s1, tzinfo=dt.timezone.utc),
        end=dt.datetime(2026, 6, 10, h2, m2, s2, tzinfo=dt.timezone.utc),
    )


@pytest.mark.parametrize(
    "items, expected",
    [
        ([_av(10, 0, 0, 11, 0, 0), _av(12, 0, 0, 13, 0, 0)], [_av(10, 0, 0, 11, 0, 0), _av(12, 0, 0, 13, 0, 0)]),
        ([_av(10, 0, 0, 14, 0, 0), _av(11, 0, 0, 12, 0, 0)], [_av(10, 0, 0, 14, 0, 0)]),
        (
            (a for a in [_av(12, 0, 0, 13, 0, 0), _av(10, 0, 0, 11, 0, 0), _av(10, 30, 0, 12, 30, 0)]),
            [_av(10, 0, 0, 13, 0, 0)],
        ),
        ([], []),
        ([_av(10, 0, 0, 11, 0, 0), _av(11, 0, 0, 12, 0, 0)], [_av(10, 0, 0, 12, 0, 0)]),
        ([_av(10, 0, 0, 11, 0, 0)], [_av(10, 0, 0, 11, 0, 0)]),
        ([_av(10, 0, 0, 11, 0, 0), _av(10, 59, 59, 12, 0, 0)], [_av(10, 0, 0, 12, 0, 0)]),
        ([_av(10, 0, 0, 11, 0, 0), _av(11, 0, 1, 12, 0, 0)], [_av(10, 0, 0, 11, 0, 0), _av(11, 0, 1, 12, 0, 0)]),
    ],
    ids=[
        "U253-BB-01",
        "U253-BB-02",
        "U253-BB-03",
        "U253-BB-04",
        "U253-BB-05",
        "U253-BB-06",
        "U253-BB-07",
        "U253-BB-08",
    ],
)
def test_availability_union(items, expected):
    assert Availability.union(items) == expected
