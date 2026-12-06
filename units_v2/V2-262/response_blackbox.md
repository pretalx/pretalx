# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-262` (`TableFilterSet.is_set`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_262_TableFilterSet_is_set.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc theo tên (self.filters.get(name)) | P1: không có trong self.filters (None) → trả về False; P2: tồn tại trong self.filters → kiểm tra tiếp giá trị | không có |
| Giá trị bộ lọc (self.values[name]) | P1: có khóa name trong self.values | P2: thiếu khóa name trong self.values → ném KeyError |
| Trạng thái có giá trị (table_filter.has_value) | P1: trả về True → kiểm tra tiếp is_default; P2: trả về False → trả về False | không có |
| Trạng thái mặc định (table_filter.is_default) | P1: trả về False (khác mặc định) → trả về True; P2: trả về True (đang là mặc định) → trả về False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-262-BB-01` | Phân hoạch | self.filters.get(name): P1 | self.filters = {}, self.values = {} | is_set("unknown") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-02` | Phân hoạch | self.filters.get(name): P2; self.values: P1; has_value: P1; is_default: P1 | filters={"state": f} (has_value=True, is_default=False), values={"state": "acc"} | is_set("state") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-03` | Phân hoạch | self.filters.get(name): P2; self.values: P1; has_value: P1; is_default: P2 | filters={"state": f} (has_value=True, is_default=True), values={"state": "all"} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-04` | Phân hoạch | self.filters.get(name): P2; self.values: P1; has_value: P2; is_default: P1 | filters={"state": f} (has_value=False, is_default=False), values={"state": None} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-05` | Phân hoạch | self.filters.get(name): P2; self.values: P2 | filters={"state": f}, values={} | is_set("state") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_262_TableFilterSet_is_set.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_262_TableFilterSet_is_set.py
"""V2-262 (TableFilterSet.is_set) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương: bộ lọc theo tên (self.filters.get(name)), giá trị trong self.values, has_value, is_default
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.tables.filters import TableFilterSet

pytestmark = pytest.mark.unit

def _make_filter(has_value, is_default):
    return SimpleNamespace(
        has_value=lambda v: has_value,
        is_default=lambda v: is_default,
    )

def test_V2_262_BB_01():
    fs = SimpleNamespace(filters={}, values={})
    assert TableFilterSet.is_set(fs, "unknown") is False

def test_V2_262_BB_02():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, False)},
        values={"state": "acc"},
    )
    assert TableFilterSet.is_set(fs, "state") is True

def test_V2_262_BB_03():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, True)},
        values={"state": "all"},
    )
    assert TableFilterSet.is_set(fs, "state") is False

def test_V2_262_BB_04():
    fs = SimpleNamespace(
        filters={"state": _make_filter(False, False)},
        values={"state": None},
    )
    assert TableFilterSet.is_set(fs, "state") is False

def test_V2_262_BB_05():
    fs = SimpleNamespace(
        filters={"state": _make_filter(True, False)},
        values={},
    )
    with pytest.raises(KeyError):
        TableFilterSet.is_set(fs, "state")
```
