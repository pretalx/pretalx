# Kiểm thử Hộp đen hợp nhất — V2-320 (`TableExportTable.count_filters`)

- **File nguồn:** `src/pretalx/orga/tables/table_export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_320_TableExportTable_count_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bộ lọc đang áp dụng (record.filters) | Số lượng phần tử (bước nhảy 1) | 3 bộ lọc | 0 bộ lọc (rỗng, không thể < 0); 1 bộ lọc; 2 bộ lọc |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lớp bảng xuất (record.table_class).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc của bản xuất (record.filters) | P1: không có hoặc rỗng (None hoặc {}); P2: khác rỗng nhưng mọi giá trị khớp mặc định; P3: khác rỗng và có ít nhất 1 bộ lọc khác mặc định | Không có |
| Lớp bảng xuất (record.table_class) | P1: lớp bảng hợp lệ (hoặc None) truyền vào hàm lấy mặc định | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-320-BB-01` | Phân hoạch | record.filters: P1 (None) | record = SimpleNamespace(filters=None, table_class=FakeTable) | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-02` | Phân hoạch | record.filters: P2 | defaults = {'state': ['submitted']}; record.filters = {'state': ['submitted']} | TableExportTable.count_filters(self_gia, record) | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-03` | Phân hoạch | record.filters: P3 | defaults = {'state': ['submitted']}; record.filters = {'state': ['accepted'], 'track': '1'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-04` | Phân hoạch | record.filters: P3 (hỗn hợp trùng và khác mặc định) | defaults = {'state': ['submitted'], 'q': ['abc']}; record.filters = {'state': 'submitted', 'q': 'xyz'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-05` | Biên | len(record.filters) = 0 ({}) | record.filters = {} | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-06` | Cận biên | len(record.filters) = 1 (min+1, 1 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-07` | Cận biên | len(record.filters) = 2 (2 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted', 'track': '2'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |
