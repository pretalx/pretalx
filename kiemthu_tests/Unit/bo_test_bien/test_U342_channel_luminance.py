# U342 (_channel_luminance) — Bộ test Biên & Cận biên


import pytest


from pretalx.common.text.phrases import phrases


from pretalx.common.ui import Button, _channel_luminance


class Sub(Button):
    icon = "plus"


@pytest.mark.parametrize('c, expected', [(0, 0.0), (0.03928, 0.0030402), (1, 1.0), (0.01, 0.000774), (0.03927, 0.0030395), (0.03929, 0.0030403), (0.99, 0.9774019)], ids=['U342-BB-03', 'U342-BB-04', 'U342-BB-05', 'U342-BB-06', 'U342-BB-07', 'U342-BB-08', 'U342-BB-09'])
def test_channel_luminance(c, expected):
    assert _channel_luminance(c) == pytest.approx(expected, abs=1e-6)


def test_U342_BB_10():
    assert _channel_luminance(-0.01) == pytest.approx(-0.000774, abs=1e-6)
    assert _channel_luminance(1.01) == pytest.approx(1.0229, abs=1e-4)
