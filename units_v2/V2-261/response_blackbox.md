# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-261` (`BooleanFilter.selected_values`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_261_BooleanFilter_selected_values.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: None → [EMPTY_VALUE]; P2: True (hoặc truthy khác None) → ["true"]; P3: False (hoặc falsy khác None) → ["false"] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-261-BB-01` | Phân hoạch | value: P1 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, None) | [EMPTY_VALUE] (["__none__"]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-02` | Phân hoạch | value: P2 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, True) | ["true"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-03` | Phân hoạch | value: P3 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, False) | ["false"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-04` | Phân hoạch | value: P3 (falsy khác None) | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, 0) | ["false"] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_261_BooleanFilter_selected_values.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_261_BooleanFilter_selected_values.py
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
```
