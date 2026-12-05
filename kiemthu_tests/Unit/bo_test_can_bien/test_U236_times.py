# U236 (times) — Bộ test Cận biên
import pytest
from pretalx.common.templatetags.times import times


@pytest.mark.parametrize('value, expected', [(0, '0 times'), (3, '3 times')], ids=['U236-BB-05', 'U236-BB-06'])
def test_times(value, expected):
    assert str(times(value)) == expected
