# Bộ kiểm thử Hộp đen hợp nhất — V2-032 (`PretalxTable.configure`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_032_PretalxTable_configure.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `header HX-Pretalx-Print`, `GET ?print=`, `request.user.is_authenticated`, `GET ordering (prefixed_order_by_field)`, `Input [self, request] → preferences đã lưu (ordering/columns/page_size)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `header HX-Pretalx-Print` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| `GET ?print=` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tên cột hợp lệ; P2: rỗng/không hợp lệ | - | không có biên số – chỉ phân hoạch |
| `request.user.is_authenticated` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `GET ordering (prefixed_order_by_field)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có, hợp lệ; P2: có nhưng không hợp lệ; P3: không có | - | không có biên số – chỉ phân hoạch |
| `Input [self, request] → preferences đã lưu (ordering/columns/page_size)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không có | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U093-BB-01` | Phân hoạch | header HX-Pretalx-Print: P2; request.user.is_authenticated: P2 | AnonymousUser, GET rỗng | table.configure(request) | trả None; cột hiển thị = default_columns; không áp ordering (_ordering_applied=False) | Đúng như kết quả mong đợi | **Pass** |
| `U093-BB-02` | Phân hoạch | header HX-Pretalx-Print: P2; request.user.is_authenticated: P1; GET ordering: P1; preferences đã lưu: P2 | user có prefs rỗng; GET ?sort=-title (title sortable) | table.configure(request) | preferences 'tables.<Tên>.ordering' = ['-title'] (commit); data.data sắp theo ('-title','pk'); _order_by=('-title',); _ordering_applied=True | Đúng như kết quả mong đợi | **Pass** |
| `U093-BB-03` | Phân hoạch | request.user.is_authenticated: P1; GET ordering: P2; preferences đã lưu: P2 | GET ?sort=unknown | table.configure(request) | không lưu preferences; không áp ordering | Đúng như kết quả mong đợi | **Pass** |
| `U093-BB-04` | Phân hoạch | request.user.is_authenticated: P1; GET ordering: P3; preferences đã lưu: P1 | user đăng nhập; prefs ordering=['state','deleted_q'], columns=['state'], page_size=50; GET không có sort | table.configure(request) | trả 50; chỉ state (+pk, actions) visible; áp ordering ['state'] ('deleted_q' là cột không còn tồn tại nên bị loại), _ordering_applied=True; không ghi prefs | Đúng như kết quả mong đợi | **Pass** |
| `U093-BB-05` | Phân hoạch | header HX-Pretalx-Print: P1; GET ?print=: P1; preferences đã lưu: P1 | header HX-Pretalx-Print='1'; GET ?print=title&print=xxx; prefs columns=['state'] | table.configure(request) | cột visible = title (ghi đè prefs; 'xxx' bị loại) | Đúng như kết quả mong đợi | **Pass** |
| `U093-BB-06` | Phân hoạch | header HX-Pretalx-Print: P1; GET ?print=: P2 | header có, ?print= rỗng; prefs columns=['state'] | table.configure(request) | dùng prefs ['state'] | Đúng như kết quả mong đợi | **Pass** |
