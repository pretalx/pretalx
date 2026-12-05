# V2-266 · `PretalxTable.configure_export` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 263–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_266_PretalxTable_configure_export.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``columns``, ``ordering``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``columns`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(columns)`: 0 (biên dưới, fallback), 1 (cận biên dưới) | Xét biên mạnh (OFAT) |
| ``ordering`` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(ordering)`: 0 (biên dưới), 1 (cận biên dưới) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-266-BB-04 | Biên | `len(columns) = 0`, `len(ordering) = 0` | `default_export_columns=["code"]` | `configure_export([], ordering=[])` | `_set_columns(["code"])`, `_apply_ordering` không được gọi | Đúng như kết quả mong đợi | Pass |
| V2-266-BB-05 | Cận biên | `len(columns) = 1`, `len(ordering) = 1` | `default_export_columns=["code"]`, `_validate_ordering` trả nguyên danh sách | `configure_export(["title"], ordering=["title"])` | `_set_columns(["title"])`, `_apply_ordering` được gọi với `["title"]`, `_order_by == OrderByTuple(["title"])`, `_ordering_applied is True` | Đúng như kết quả mong đợi | Pass |
