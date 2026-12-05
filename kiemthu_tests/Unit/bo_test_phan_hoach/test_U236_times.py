# U236 (times) — Bộ test Phân hoạch
import pytest
from pretalx.common.templatetags.times import times


@pytest.mark.parametrize('value, expected', [('many', 'many times'), (None, '')], ids=['U236-BB-01', 'U236-BB-02'])
def test_times(value, expected):
    assert str(times(value)) == expected
