"""V2-285 (LargeResultSetPage.end_index) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.object_list, self.start_index()
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.views.pagination import LargeResultSetPage
import pytest

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_285_BB_01_empty_object_list_returns_zero():
    page = SimpleNamespace(object_list=[], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 0

def test_V2_285_BB_02_non_empty_first_page():
    page = SimpleNamespace(object_list=["a", "b", "c"], start_index=lambda: 1)
    assert LargeResultSetPage.end_index(page) == 3

def test_V2_285_BB_03_non_empty_subsequent_page():
    page = SimpleNamespace(object_list=["x", "y"], start_index=lambda: 11)
    assert LargeResultSetPage.end_index(page) == 12

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    ("object_list", "start_idx", "expected"),
    [
        ([], 1, 0),
        (["item1"], 1, 1),
        (["item1"], 2, 2),
        (["item1", "item2"], 1, 2),
    ],
    ids=["V2-285-BB-04", "V2-285-BB-05", "V2-285-BB-06", "V2-285-BB-07"],
)
def test_end_index_boundaries(object_list, start_idx, expected):
    page = SimpleNamespace(object_list=object_list, start_index=lambda: start_idx)
    assert LargeResultSetPage.end_index(page) == expected
