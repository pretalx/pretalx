# U236 (times) — Bộ test Biên
import pytest
from pretalx.common.templatetags.times import times


@pytest.mark.parametrize('value, expected', [(2, 'twice')], ids=['U236-BB-04'])
def test_times(value, expected):
    assert str(times(value)) == expected


def test_U236_BB_03():
    assert [str(times(1)), str(times("1"))] == ["once", "once"]
