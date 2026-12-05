# V2-320 · `TableExportTable.count_filters` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/table_export.py` (dòng 76–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_320_TableExportTable_count_filters.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `record.filters`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `record.table_class`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `record.filters` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(record.filters)`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `record.table_class` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-320-BB-05 | Biên | `len(record.filters) = 0` (`{}`) | `record.filters = {}` | `TableExportTable.count_filters(self_gia, record)` | `0`, không gọi `get_filter_defaults` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-06 | Cận biên | `len(record.filters) = 1` (min+1, 1 filter khác mặc định) | `defaults = {}`; `record.filters = {"state": "accepted"}` | `TableExportTable.count_filters(self_gia, record)` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-07 | Cận biên | `len(record.filters) = 2` (2 filter khác mặc định) | `defaults = {}`; `record.filters = {"state": "accepted", "track": "2"}` | `TableExportTable.count_filters(self_gia, record)` | `2` | Đúng như kết quả mong đợi | Pass |
