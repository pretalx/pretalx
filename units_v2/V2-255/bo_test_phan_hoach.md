# V2-255 · `ColourColumn.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 138–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_255_ColourColumn_render.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: có thuộc tính `.color` (dùng `value.color` và `str(value)`); P2: không có thuộc tính `.color` (VD `str`, dùng `record.color` và `value`) | không có | không có biên số – chỉ phân hoạch |
| `record` | P1: đối tượng có thuộc tính `.color` | P2: đối tượng không có `.color` (khi `value` không có `.color` → `AttributeError`) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-255-BB-01 | value: P1; record: P1 | stub `color_dot`; `value` có `.color="#ff0000"` và `__str__() -> "Python"` | `col.render(value, record)` | Gọi `color_dot(color="#ff0000", label="Python")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-255-BB-02 | value: P2; record: P1 | stub `color_dot`; `value="Backend"`, `record.color="#00ff00"` | `col.render("Backend", record)` | Gọi `color_dot(color="#00ff00", label="Backend")` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-255-BB-03 | value: P2; record: P2 | stub `color_dot`; `value="Backend"`, `record=object()` không có `.color` | `col.render("Backend", object())` | Phát sinh `AttributeError` | Đúng như kết quả mong đợi | Pass |
