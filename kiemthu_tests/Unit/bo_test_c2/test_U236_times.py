# U236 (times) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.times import times


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("value", "expected"),
    (
        (None, ""),
        (1, "once"),
        ("1", "once"),
        (2, "twice"),
        ("2", "twice"),
        (3, "3 times"),
        ("0", "0 times"),
    ),
)
def test_times(value, expected):
    assert str(times(value)) == expected
