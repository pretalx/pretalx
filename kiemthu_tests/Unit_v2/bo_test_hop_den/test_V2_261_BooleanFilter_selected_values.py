"""V2-261 (BooleanFilter.selected_values) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.tables.filters import BooleanFilter, EMPTY_VALUE

pytestmark = pytest.mark.unit

def test_V2_261_BB_01():
    assert BooleanFilter.selected_values(SimpleNamespace(), None) == [EMPTY_VALUE]

def test_V2_261_BB_02():
    assert BooleanFilter.selected_values(SimpleNamespace(), True) == ["true"]

def test_V2_261_BB_03():
    assert BooleanFilter.selected_values(SimpleNamespace(), False) == ["false"]

def test_V2_261_BB_04():
    assert BooleanFilter.selected_values(SimpleNamespace(), 0) == ["false"]
