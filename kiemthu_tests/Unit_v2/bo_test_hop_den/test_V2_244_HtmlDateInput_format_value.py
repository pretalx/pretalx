"""V2-244 (HtmlDateInput.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (dt.date(2024, 2, 28), "2024-02-28"),
        (dt.date(2024, 2, 29), "2024-02-29"),
        (dt.date(2024, 3, 1), "2024-03-01"),
        (dt.date(2024, 12, 30), "2024-12-30"),
        (dt.date(2024, 12, 31), "2024-12-31"),
        (dt.date(2025, 1, 1), "2025-01-01"),
    ],
)
def test_v2_244_bva_date_boundaries(value, expected):
    assert HtmlDateInput.format_value(SimpleNamespace(), value) == expected
