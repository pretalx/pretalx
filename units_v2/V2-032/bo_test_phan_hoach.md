# U093 · `PretalxTable.configure` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 530–578)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U093_PretalxTable_configure.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `header HX-Pretalx-Print`, `GET ?print=`, `request.user.is_authenticated`, `GET ordering (prefixed_order_by_field)`, `Input [self, request] → preferences đã lưu (ordering/columns/page_size)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| header HX-Pretalx-Print | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| GET ?print= | P1: tên cột hợp lệ; P2: rỗng/không hợp lệ | - | không có biên số – chỉ phân hoạch |
| request.user.is_authenticated | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| GET ordering (prefixed_order_by_field) | P1: có, hợp lệ; P2: có nhưng không hợp lệ; P3: không có | - | không có biên số – chỉ phân hoạch |
| Input [self, request] → preferences đã lưu (ordering/columns/page_size) | P1: có; P2: không có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U093-BB-01 | header HX-Pretalx-Print: P2; request.user.is_authenticated: P2 | AnonymousUser, GET rỗng | table.configure(request) | trả None; cột hiển thị = default_columns; không áp ordering (_ordering_applied=False) | Đúng như kết quả mong đợi | Pass |
| U093-BB-02 | header HX-Pretalx-Print: P2; request.user.is_authenticated: P1; GET ordering: P1; preferences đã lưu: P2 | user có prefs rỗng; GET ?sort=-title (title sortable) | table.configure(request) | preferences 'tables.<Tên>.ordering' = ['-title'] (commit); data.data sắp theo ('-title','pk'); _order_by=('-title',); _ordering_applied=True | Đúng như kết quả mong đợi | Pass |
| U093-BB-03 | request.user.is_authenticated: P1; GET ordering: P2; preferences đã lưu: P2 | GET ?sort=unknown | table.configure(request) | không lưu preferences; không áp ordering | Đúng như kết quả mong đợi | Pass |
| U093-BB-04 | request.user.is_authenticated: P1; GET ordering: P3; preferences đã lưu: P1 | user đăng nhập; prefs ordering=['state','deleted_q'], columns=['state'], page_size=50; GET không có sort | table.configure(request) | trả 50; chỉ state (+pk, actions) visible; áp ordering ['state'] ('deleted_q' là cột không còn tồn tại nên bị loại), _ordering_applied=True; không ghi prefs | Đúng như kết quả mong đợi | Pass |
| U093-BB-05 | header HX-Pretalx-Print: P1; GET ?print=: P1; preferences đã lưu: P1 | header HX-Pretalx-Print='1'; GET ?print=title&print=xxx; prefs columns=['state'] | table.configure(request) | cột visible = title (ghi đè prefs; 'xxx' bị loại) | Đúng như kết quả mong đợi | Pass |
| U093-BB-06 | header HX-Pretalx-Print: P1; GET ?print=: P2 | header có, ?print= rỗng; prefs columns=['state'] | table.configure(request) | dùng prefs ['state'] | Đúng như kết quả mong đợi | Pass |
