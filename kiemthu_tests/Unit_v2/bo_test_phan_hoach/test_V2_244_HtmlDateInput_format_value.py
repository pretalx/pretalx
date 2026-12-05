"""V2-244 (HtmlDateInput.format_value) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-244 (HtmlDateInput.format_value) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

pytestmark = pytest.mark.unit


def test_v2_244_bb_01_date_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), dt.date(2025, 5, 9)) == "2025-05-09"


def test_v2_244_bb_02_datetime_value():
    assert (
        HtmlDateInput.format_value(SimpleNamespace(), dt.datetime(2025, 5, 9, 14, 30, 0))
        == "2025-05-09"
    )


def test_v2_244_bb_03_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "2025-05-09") == "2025-05-09"


def test_v2_244_bb_04_none_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), None) is None


def test_v2_244_bb_05_empty_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "") == ""


def test_v2_244_bb_06_int_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), 12345) == 12345
