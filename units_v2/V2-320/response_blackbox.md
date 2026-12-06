# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-320` (`TableExportTable.count_filters`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/table_export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_320_TableExportTable_count_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bộ lọc đang áp dụng (record.filters) | Số lượng phần tử (bước nhảy 1) | 3 bộ lọc | 0 bộ lọc (rỗng, không thể < 0); 1 bộ lọc; 2 bộ lọc |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lớp bảng xuất (record.table_class).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc của bản xuất (record.filters) | P1: không có hoặc rỗng (None hoặc {}); P2: khác rỗng nhưng mọi giá trị khớp mặc định; P3: khác rỗng và có ít nhất 1 bộ lọc khác mặc định | Không có |
| Lớp bảng xuất (record.table_class) | P1: lớp bảng hợp lệ (hoặc None) truyền vào hàm lấy mặc định | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-320-BB-01` | Phân hoạch | record.filters: P1 (None) | record = SimpleNamespace(filters=None, table_class=FakeTable) | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-02` | Phân hoạch | record.filters: P2 | defaults = {'state': ['submitted']}; record.filters = {'state': ['submitted']} | TableExportTable.count_filters(self_gia, record) | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-03` | Phân hoạch | record.filters: P3 | defaults = {'state': ['submitted']}; record.filters = {'state': ['accepted'], 'track': '1'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-04` | Phân hoạch | record.filters: P3 (hỗn hợp trùng và khác mặc định) | defaults = {'state': ['submitted'], 'q': ['abc']}; record.filters = {'state': 'submitted', 'q': 'xyz'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-05` | Biên | len(record.filters) = 0 ({}) | record.filters = {} | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-06` | Cận biên | len(record.filters) = 1 (min+1, 1 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-07` | Cận biên | len(record.filters) = 2 (2 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted', 'track': '2'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_320_TableExportTable_count_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_320_TableExportTable_count_filters.py
"""V2-320 (TableExportTable.count_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): record.filters
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record.table_class
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.tables.table_export import TableExportTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_v2_320_bb_01_filters_none():
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters=None, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()

def test_v2_320_bb_02_all_filters_match_defaults():
    get_defaults = MagicMock(return_value={"state": ["submitted"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"state": ["submitted"]}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_called_once_with(object)

def test_v2_320_bb_03_all_filters_differ_from_defaults():
    get_defaults = MagicMock(return_value={"state": ["submitted"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": ["accepted"], "track": "1"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 2
    get_defaults.assert_called_once_with(object)

def test_v2_320_bb_04_mixed_default_and_non_default_filters():
    get_defaults = MagicMock(return_value={"state": ["submitted"], "q": ["abc"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": "submitted", "q": "xyz"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 1

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_v2_320_bb_05_boundary_empty_filters():
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()

def test_v2_320_bb_06_boundary_one_filter():
    get_defaults = MagicMock(return_value={})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"state": "accepted"}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 1

def test_v2_320_bb_07_boundary_two_filters():
    get_defaults = MagicMock(return_value={})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(
        filters={"state": "accepted", "track": "2"},
        table_class=object,
    )

    assert TableExportTable.count_filters(table, record) == 2
```
