# Kiểm thử Hộp đen hợp nhất — V2-032 (`PretalxTable.configure`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_032_PretalxTable_configure.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Header HX-Pretalx-Print | P1: có; P2: không | — |
| GET ?print= | P1: tên cột hợp lệ; P2: rỗng/không hợp lệ | — |
| Request.user.is_authenticated | P1: True; P2: False | — |
| GET ordering (prefixed_order_by_field) | P1: có, hợp lệ; P2: có nhưng không hợp lệ; P3: không có | — |
| Preferences đã lưu (ordering/columns/page_size) | P1: có; P2: không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-032-BB-01` | Phân hoạch | header HX-Pretalx-Print: P2; request.user.is_authenticated: P2 | AnonymousUser, GET rỗng | table.configure(request) | trả None; cột hiển thị = default_columns; không áp ordering (_ordering_applied=False) | Đúng như kết quả mong đợi | **Pass** |
| `V2-032-BB-02` | Phân hoạch | header HX-Pretalx-Print: P2; request.user.is_authenticated: P1; GET ordering: P1; preferences đã lưu: P2 | user có prefs rỗng; GET ?sort=-title (title sortable) | table.configure(request) | preferences 'tables.<Tên>.ordering' = ['-title'] (commit); data.data sắp theo ('-title','pk'); _order_by=('-title',); _ordering_applied=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-032-BB-03` | Phân hoạch | request.user.is_authenticated: P1; GET ordering: P2; preferences đã lưu: P2 | GET ?sort=unknown | table.configure(request) | không lưu preferences; không áp ordering | Đúng như kết quả mong đợi | **Pass** |
| `V2-032-BB-04` | Phân hoạch | request.user.is_authenticated: P1; GET ordering: P3; preferences đã lưu: P1 | user đăng nhập; prefs ordering=['state','deleted_q'], columns=['state'], page_size=50; GET không có sort | table.configure(request) | trả 50; chỉ state (+pk, actions) visible; áp ordering ['state'] ('deleted_q' là cột không còn tồn tại nên bị loại), _ordering_applied=True; không ghi prefs | Đúng như kết quả mong đợi | **Pass** |
| `V2-032-BB-05` | Phân hoạch | header HX-Pretalx-Print: P1; GET ?print=: P1; preferences đã lưu: P1 | header HX-Pretalx-Print='1'; GET ?print=title&print=xxx; prefs columns=['state'] | table.configure(request) | cột visible = title (ghi đè prefs; 'xxx' bị loại) | Đúng như kết quả mong đợi | **Pass** |
| `V2-032-BB-06` | Phân hoạch | header HX-Pretalx-Print: P1; GET ?print=: P2 | header có, ?print= rỗng; prefs columns=['state'] | table.configure(request) | dùng prefs ['state'] | Đúng như kết quả mong đợi | **Pass** |
