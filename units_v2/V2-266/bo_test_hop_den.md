# Kiểm thử Hộp đen hợp nhất — V2-266 (`PretalxTable.configure_export`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_266_PretalxTable_configure_export.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Columns | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | `len(columns)`: 0 (biên dưới, fallback), 1 (cận biên dưới) |
| Ordering | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | `len(ordering)`: 0 (biên dưới), 1 (cận biên dưới) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Columns | P1: danh sách không rỗng → truyền trực tiếp cho _set_columns; P2: None hoặc [] → fallback sang self.default_export_columns | không có |
| Ordering | P1: None hoặc [] → không áp dụng sắp xếp; P2: danh sách ordering hợp lệ (sau _validate_ordering không rỗng) → gọi _apply_ordering, gán _order_by = OrderByTuple(...), _ordering_applied = True; P3: danh sách ordering không hợp lệ bị _validate_ordering lọc hết thành [] → không áp dụng sắp xếp | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-266-BB-01` | Phân hoạch | columns: P1; ordering: P1 | default_export_columns=["id"], data.data=[1, 2] | configure_export(["title", "state"], ordering=None) | for_export is True, _set_columns(["title", "state"]), _prefetch_column_data() được gọi, _apply_ordering không gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-02` | Phân hoạch | columns: P2; ordering: P2 | default_export_columns=["id", "title"], _validate_ordering trả ["-title"] | configure_export(None, ordering=["-title"]) | _set_columns(["id", "title"]), data.data được cập nhật bởi _apply_ordering, _order_by == OrderByTuple(["-title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-03` | Phân hoạch | columns: P1; ordering: P3 | _validate_ordering lọc bỏ hết trả [] | configure_export(["title"], ordering=["invalid"]) | _validate_ordering(["invalid"]) được gọi, _apply_ordering không được gọi, _ordering_applied không bị đặt True | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-04` | Biên | len(columns) = 0, len(ordering) = 0 | default_export_columns=["code"] | configure_export([], ordering=[]) | _set_columns(["code"]), _apply_ordering không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-266-BB-05` | Cận biên | len(columns) = 1, len(ordering) = 1 | default_export_columns=["code"], _validate_ordering trả nguyên danh sách | configure_export(["title"], ordering=["title"]) | _set_columns(["title"]), _apply_ordering được gọi với ["title"], _order_by == OrderByTuple(["title"]), _ordering_applied is True | Đúng như kết quả mong đợi | **Pass** |
