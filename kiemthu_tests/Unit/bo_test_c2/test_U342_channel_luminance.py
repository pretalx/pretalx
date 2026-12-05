# U342 (_channel_luminance) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.ui import Button, _channel_luminance


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("channel", "expected"),
    (
        (0.0, 0.0),
        (0.03928, 0.03928 / 12.92),
        (0.5, ((0.5 + 0.055) / 1.055) ** 2.4),
        (1.0, 1.0),
    ),
)
def test_channel_luminance(channel, expected):
    assert _channel_luminance(channel) == pytest.approx(expected)
