# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-285` (`LargeResultSetPage.end_index`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/pagination.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_285_LargeResultSetPage_end_index.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử trên trang (self.object_list) | Số lượng phần tử (bước nhảy 1) | 3 phần tử | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên trên của 1) |
| Chỉ số bắt đầu trang (self.start_index()) | Số nguyên (bước nhảy 1) | 11 | 1 (biên dưới trang đầu, không thể < 1 theo chỉ số từ 1), 2 (cận biên trên của 1) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách phần tử trên trang (self.object_list) | P1: Rỗng (0 phần tử, trả về 0); P2: Có từ 1 phần tử trở lên | không có |
| Chỉ số bắt đầu trang (self.start_index()) | P1: Trang đầu tiên (bằng 1); P2: Các trang tiếp theo (lớn hơn 1) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-285-BB-01` | Phân hoạch | object_list: P1 (len == 0) | self.object_list = [], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-02` | Phân hoạch | object_list: P2; start_index: P1 | self.object_list = ['a', 'b', 'c'], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-03` | Phân hoạch | object_list: P2; start_index: P2 | self.object_list = ['x', 'y'], self.start_index = lambda: 11 | LargeResultSetPage.end_index(page) | Trả về 12 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-04` | Biên | len(self.object_list) == 0 (biên dưới, không thể < 0) | start_index() = 1 | object_list = [] | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-05` | Cận biên | len(self.object_list) == 1 (cận biên dưới); start_index() == 1 (biên dưới) | start_index() = 1 | object_list = ['item1'] | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-06` | Cận biên | len(self.object_list) == 1; start_index() == 2 (cận biên trên của 1) | start_index() = 2 | object_list = ['item1'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-07` | Cận biên | len(self.object_list) == 2 (cận biên trên của 1); start_index() == 1 | start_index() = 1 | object_list = ['item1', 'item2'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_285_LargeResultSetPage_end_index.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_285_LargeResultSetPage_end_index.py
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
```
