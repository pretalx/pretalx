# U342 (_channel_luminance) — Bộ test Phân hoạch
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.common.ui import Button, _channel_luminance


class Sub(Button):
    icon = "plus"


@pytest.mark.parametrize('c, expected', [(0.02, 0.001548), (0.5, 0.2140411)], ids=['U342-BB-01', 'U342-BB-02'])
def test_channel_luminance(c, expected):
    assert _channel_luminance(c) == pytest.approx(expected, abs=1e-6)
