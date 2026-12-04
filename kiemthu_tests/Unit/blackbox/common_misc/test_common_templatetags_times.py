import pytest

from pretalx.common.templatetags.times import times


@pytest.mark.parametrize(
    "value, expected",
    [("many", "many times"), (None, ""), (2, "twice"), (0, "0 times"), (3, "3 times")],
    ids=["U236-BB-01", "U236-BB-02", "U236-BB-04", "U236-BB-05", "U236-BB-06"],
)
def test_times(value, expected):
    assert str(times(value)) == expected


def test_U236_BB_03():
    assert [str(times(1)), str(times("1"))] == ["once", "once"]
