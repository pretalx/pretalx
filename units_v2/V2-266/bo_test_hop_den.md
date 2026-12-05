# Bộ kiểm thử Hộp đen hợp nhất — V2-266 (`PretalxTable.configure_export`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_266_PretalxTable_configure_export.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `columns` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(columns)`: 0 (biên dưới, fallback), 1 (cận biên dưới).
  - `ordering` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(ordering)`: 0 (biên dưới), 1 (cận biên dưới).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `columns` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách không rỗng → truyền trực tiếp cho _set_columns; P2: None hoặc [] → fallback sang self.default_export_columns | không có | `len(columns)`: 0 (biên dưới, fallback), 1 (cận biên dưới) |
| `ordering` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None hoặc [] → không áp dụng sắp xếp; P2: danh sách ordering hợp lệ (sau _validate_ordering không rỗng) → gọi _apply_ordering, gán _order_by = OrderByTuple(...), _ordering_applied = True; P3: danh sách ordering không hợp lệ bị _validate_ordering lọc hết thành [] → không áp dụng sắp xếp | không có | `len(ordering)`: 0 (biên dưới), 1 (cận biên dưới) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-266-BB-01` | Phân hoạch | columns: P1; ordering: P1 | default_export_columns=["id"], data.data=[1, 2] | configure_export(["title", "state"], ordering=None) | for_export is True, _set_columns(["title", "state"]), _prefetch_column_data() được gọi, _apply_ordering không gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-02` | Phân hoạch | columns: P2; ordering: P2 | default_export_columns=["id", "title"], _validate_ordering trả ["-title"] | configure_export(None, ordering=["-title"]) | _set_columns(["id", "title"]), data.data được cập nhật bởi _apply_ordering, _order_by == OrderByTuple(["-title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-03` | Phân hoạch | columns: P1; ordering: P3 | _validate_ordering lọc bỏ hết trả [] | configure_export(["title"], ordering=["invalid"]) | _validate_ordering(["invalid"]) được gọi, _apply_ordering không được gọi, _ordering_applied không bị đặt True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-04` | Biên | len(columns) = 0, len(ordering) = 0 | default_export_columns=["code"] | configure_export([], ordering=[]) | _set_columns(["code"]), _apply_ordering không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-05` | Cận biên | len(columns) = 1, len(ordering) = 1 | default_export_columns=["code"], _validate_ordering trả nguyên danh sách | configure_export(["title"], ordering=["title"]) | _set_columns(["title"]), _apply_ordering được gọi với ["title"], _order_by == OrderByTuple(["title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
