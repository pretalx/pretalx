# U342 (_channel_luminance) — Bộ test Biên
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.common.ui import Button, _channel_luminance


class Sub(Button):
    icon = "plus"


@pytest.mark.parametrize('c, expected', [(0, 0.0), (0.03928, 0.0030402), (1, 1.0)], ids=['U342-BB-03', 'U342-BB-04', 'U342-BB-05'])
def test_channel_luminance(c, expected):
    assert _channel_luminance(c) == pytest.approx(expected, abs=1e-6)
