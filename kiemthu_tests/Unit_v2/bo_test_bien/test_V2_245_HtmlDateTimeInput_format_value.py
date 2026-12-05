"""V2-245 (HtmlDateTimeInput.format_value) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-245 (HtmlDateTimeInput.format_value) — Bộ test Biên & Cận biên
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateTimeInput

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (dt.datetime(2025, 12, 31, 23, 59, 59), "2025-12-31T23:59"),
        (dt.datetime(2026, 1, 1, 0, 0, 0), "2026-01-01T00:00"),
        (dt.datetime(2026, 1, 1, 0, 0, 1), "2026-01-01T00:00"),
    ],
)
def test_v2_245_bva_datetime_boundaries(value, expected):
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), value) == expected
