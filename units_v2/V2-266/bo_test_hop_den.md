# Kiểm thử Hộp đen hợp nhất — V2-266 (`PretalxTable.configure_export`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_266_PretalxTable_configure_export.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cột xuất (columns) | Số lượng phần tử (bước nhảy 1) | 2 cột | 0 (biên dưới, không thể < 0, dùng cột mặc định), 1 (cận biên dưới) |
| Số tiêu chí sắp xếp (ordering) | Số lượng phần tử (bước nhảy 1) | 2 tiêu chí | 0 (biên dưới, không thể < 0, không sắp xếp), 1 (cận biên dưới) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách cột xuất (columns) | P1: Danh sách có từ 1 cột trở lên (truyền trực tiếp); P2: Rỗng hoặc None (dùng cột mặc định default_export_columns) | không có |
| Danh sách tiêu chí sắp xếp (ordering) | P1: Rỗng hoặc None (không sắp xếp); P2: Có tiêu chí hợp lệ sau kiểm tra (áp dụng sắp xếp); P3: Toàn bộ tiêu chí bị lọc bỏ sau kiểm tra (không sắp xếp) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-266-BB-01` | Phân hoạch | columns: P1; ordering: P1 | default_export_columns=["id"], data.data=[1, 2] | configure_export(["title", "state"], ordering=None) | for_export is True, _set_columns(["title", "state"]), _prefetch_column_data() được gọi, _apply_ordering không gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-02` | Phân hoạch | columns: P2; ordering: P2 | default_export_columns=["id", "title"], _validate_ordering trả ["-title"] | configure_export(None, ordering=["-title"]) | _set_columns(["id", "title"]), data.data được cập nhật bởi _apply_ordering, _order_by == OrderByTuple(["-title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-03` | Phân hoạch | columns: P1; ordering: P3 | _validate_ordering lọc bỏ hết trả [] | configure_export(["title"], ordering=["invalid"]) | _validate_ordering(["invalid"]) được gọi, _apply_ordering không được gọi, _ordering_applied không bị đặt True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-04` | Biên | len(columns) = 0 (biên dưới, không thể < 0); ordering tại nom | default_export_columns=["code"], _validate_ordering trả nguyên danh sách | configure_export([], ordering=["-title", "state"]) | _set_columns(["code"]), _apply_ordering được gọi với ["-title", "state"], _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-05` | Cận biên | len(columns) = 1 (cận biên dưới); ordering tại nom | default_export_columns=["code"], _validate_ordering trả nguyên danh sách | configure_export(["title"], ordering=["-title", "state"]) | _set_columns(["title"]), _apply_ordering được gọi với ["-title", "state"], _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-06` | Biên | len(ordering) = 0 (biên dưới, không thể < 0); columns tại nom | default_export_columns=["code"] | configure_export(["title", "state"], ordering=[]) | _set_columns(["title", "state"]), _apply_ordering không được gọi, _ordering_applied is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-07` | Cận biên | len(ordering) = 1 (cận biên dưới); columns tại nom | default_export_columns=["code"], _validate_ordering trả nguyên danh sách | configure_export(["title", "state"], ordering=["title"]) | _set_columns(["title", "state"]), _apply_ordering được gọi với ["title"], _order_by == OrderByTuple(["title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
