# V2-320 · `TableExportTable.count_filters` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/table_export.py` (dòng 76–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_320_TableExportTable_count_filters.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `record.filters`, `record.table_class`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`record.filters`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.filters | P1: `None` hoặc `{}` → trả về `0`; P2: khác rỗng, mọi giá trị sau `_as_values` khớp `defaults.get(param)` → trả về `0`; P3: khác rỗng, có ít nhất 1 phần tử khác `defaults.get(param)` (hoặc `param` không có trong `defaults`) → trả về số phần tử khác mặc định | không có phân hoạch không hợp lệ | độ dài `len(record.filters)`: 0, 1, 2 |
| record.table_class | P1: lớp bảng hợp lệ (hoặc `None`) truyền vào `self.get_filter_defaults` | không có phân hoạch không hợp lệ | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-320-BB-01 | record.filters: P1 (`None`) | `record = SimpleNamespace(filters=None, table_class=FakeTable)` | `TableExportTable.count_filters(self_gia, record)` | `0`, không gọi `get_filter_defaults` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-02 | record.filters: P2 | `defaults = {"state": ["submitted"]}`; `record.filters = {"state": ["submitted"]}` | `TableExportTable.count_filters(self_gia, record)` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-03 | record.filters: P3 | `defaults = {"state": ["submitted"]}`; `record.filters = {"state": ["accepted"], "track": "1"}` | `TableExportTable.count_filters(self_gia, record)` | `2` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-04 | record.filters: P3 (hỗn hợp trùng và khác mặc định) | `defaults = {"state": ["submitted"], "q": ["abc"]}`; `record.filters = {"state": "submitted", "q": "xyz"}` | `TableExportTable.count_filters(self_gia, record)` | `1` | Đúng như kết quả mong đợi | Pass |
