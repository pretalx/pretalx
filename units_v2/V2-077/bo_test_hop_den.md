# Bộ kiểm thử Hộp đen hợp nhất — V2-077 (`PretalxTable.__init__`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_077_PretalxTable___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `has_update_permission`, `has_delete_permission`, `self.default_columns`, `self._order_by (sau super().__init__)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `has_update_permission` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: None → tự tính qua has_event_permission(update_permission); P2: bool (True/False) → dùng trực tiếp | không có | không có biên số – chỉ phân hoạch |
| `has_delete_permission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → tự tính qua has_event_permission(delete_permission); P2: bool (True/False) → dùng trực tiếp | không có | không có biên số – chỉ phân hoạch |
| `self.default_columns` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: khác None (vd ["title"]) | P2: None → ImproperlyConfigured | không có biên số – chỉ phân hoạch |
| `self._order_by (sau super().__init__)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: rỗng/falsy (None, ()) → gọi _reflect_data_ordering(); P2: truthy (vd ("title",)) → không gọi _reflect_data_ordering() | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-077-BB-01` | Phân hoạch | has_update_permission: P1; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], has_event_permission trả về True cho update và False cho delete, _order_by=None | DummyTable(event=ev, user=u, for_export=True) | Gọi has_event_permission cho cả update/delete, gán has_update_permission=True, has_delete_permission=False, for_export=True, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-02` | Phân hoạch | has_update_permission: P2; has_delete_permission: P2; default_columns: P1; _order_by: P2 | DummyTable có default_columns=["title"], _order_by=("title",) | DummyTable(has_update_permission=False, has_delete_permission=True, order_by=("title",)) | Không gọi has_event_permission, gán has_update_permission=False, has_delete_permission=True, không gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-03` | Phân hoạch | default_columns: P2 | NoColsTable có default_columns=None | NoColsTable(has_update_permission=True, has_delete_permission=True) | Ném ImproperlyConfigured("NoColsTable must declare default_columns.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-04` | Phân hoạch | has_update_permission: P2; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], _order_by=() | DummyTable(has_update_permission=True, has_delete_permission=None) | Chỉ gọi has_event_permission cho delete_permission, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
