# Kiểm thử Hộp đen hợp nhất — V2-077 (`PretalxTable.__init__`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_077_PretalxTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Has_update_permission | P1: None → tự tính qua has_event_permission(update_permission); P2: bool (True/False) → dùng trực tiếp | không có |
| Has_delete_permission | P1: None → tự tính qua has_event_permission(delete_permission); P2: bool (True/False) → dùng trực tiếp | không có |
| Self.default_columns | P1: khác None (vd ["title"]) | P2: None → ImproperlyConfigured |
| Self._order_by (sau super().__init__) | P1: rỗng/falsy (None, ()) → gọi _reflect_data_ordering(); P2: truthy (vd ("title",)) → không gọi _reflect_data_ordering() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-077-BB-01` | Phân hoạch | has_update_permission: P1; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], has_event_permission trả về True cho update và False cho delete, _order_by=None | DummyTable(event=ev, user=u, for_export=True) | Gọi has_event_permission cho cả update/delete, gán has_update_permission=True, has_delete_permission=False, for_export=True, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-02` | Phân hoạch | has_update_permission: P2; has_delete_permission: P2; default_columns: P1; _order_by: P2 | DummyTable có default_columns=["title"], _order_by=("title",) | DummyTable(has_update_permission=False, has_delete_permission=True, order_by=("title",)) | Không gọi has_event_permission, gán has_update_permission=False, has_delete_permission=True, không gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-03` | Phân hoạch | default_columns: P2 | NoColsTable có default_columns=None | NoColsTable(has_update_permission=True, has_delete_permission=True) | Ném ImproperlyConfigured("NoColsTable must declare default_columns.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-077-BB-04` | Phân hoạch | has_update_permission: P2; has_delete_permission: P1; default_columns: P1; _order_by: P1 | DummyTable có default_columns=["title"], _order_by=() | DummyTable(has_update_permission=True, has_delete_permission=None) | Chỉ gọi has_event_permission cho delete_permission, gọi _reflect_data_ordering() | Đúng như kết quả mong đợi | **Pass** |
