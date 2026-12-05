# V2-266 · `PretalxTable.configure_export` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 263–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_266_PretalxTable_configure_export.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``columns``, ``ordering``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``columns``, ``ordering``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `columns` | P1: danh sách không rỗng → truyền trực tiếp cho `_set_columns`; P2: `None` hoặc `[]` → fallback sang `self.default_export_columns` | không có | `len(columns)`: 0 (biên dưới, fallback), 1 (cận biên dưới) |
| `ordering` | P1: `None` hoặc `[]` → không áp dụng sắp xếp; P2: danh sách ordering hợp lệ (sau `_validate_ordering` không rỗng) → gọi `_apply_ordering`, gán `_order_by = OrderByTuple(...)`, `_ordering_applied = True`; P3: danh sách ordering không hợp lệ bị `_validate_ordering` lọc hết thành `[]` → không áp dụng sắp xếp | không có | `len(ordering)`: 0 (biên dưới), 1 (cận biên dưới) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-266-BB-01 | `columns`: P1; `ordering`: P1 | `default_export_columns=["id"]`, `data.data=[1, 2]` | `configure_export(["title", "state"], ordering=None)` | `for_export is True`, `_set_columns(["title", "state"])`, `_prefetch_column_data()` được gọi, `_apply_ordering` không gọi | Đúng như kết quả mong đợi | Pass |
| V2-266-BB-02 | `columns`: P2; `ordering`: P2 | `default_export_columns=["id", "title"]`, `_validate_ordering` trả `["-title"]` | `configure_export(None, ordering=["-title"])` | `_set_columns(["id", "title"])`, `data.data` được cập nhật bởi `_apply_ordering`, `_order_by == OrderByTuple(["-title"])`, `_ordering_applied is True` | Đúng như kết quả mong đợi | Pass |
| V2-266-BB-03 | `columns`: P1; `ordering`: P3 | `_validate_ordering` lọc bỏ hết trả `[]` | `configure_export(["title"], ordering=["invalid"])` | `_validate_ordering(["invalid"])` được gọi, `_apply_ordering` không được gọi, `_ordering_applied` không bị đặt `True` | Đúng như kết quả mong đợi | Pass |
