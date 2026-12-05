"""V2-245 (HtmlDateTimeInput.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateTimeInput

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_v2_245_bb_01_datetime_value():
    assert (
        HtmlDateTimeInput.format_value(
            SimpleNamespace(), dt.datetime(2025, 5, 9, 14, 5, 30)
        )
        == "2025-05-09T14:05"
    )

def test_v2_245_bb_02_date_only_not_formatted():
    val = dt.date(2025, 5, 9)
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), val) == val

def test_v2_245_bb_03_string_value():
    assert (
        HtmlDateTimeInput.format_value(SimpleNamespace(), "2025-05-09T14:05")
        == "2025-05-09T14:05"
    )

def test_v2_245_bb_04_none_value():
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), None) is None

def test_v2_245_bb_05_empty_string_value():
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), "") == ""

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
