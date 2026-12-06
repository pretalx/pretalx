# Kiểm thử Hộp đen hợp nhất — V2-313 (`OutboxMailTable.value_to_recipients`)

- **File nguồn:** `src/pretalx/orga/tables/mail.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_313_OutboxMailTable_value_to_recipients.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng diễn giả nhận thư (record.to_speakers.all()) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0, 1, 2 (không thể < 0) |
| Chuỗi địa chỉ người nhận bổ sung (record.to) | Độ dài chuỗi (bước nhảy 1 ký tự) | 15 ký tự | 0, 1 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng diễn giả nhận thư (record.to_speakers.all()) | P1: rỗng (0 diễn giả); P2: từ 1 diễn giả trở lên | không có |
| Chuỗi địa chỉ người nhận bổ sung (record.to) | P1: rỗng hoặc None (không nối thêm); P2: chuỗi khác rỗng (nối thêm vào cuối danh sách) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-313-BB-01` | Phân hoạch | to_speakers: P2; record.to: P2 | to_speakers=[Alice, Bob], record.to="cc@example.com" | value_to_recipients(record) | Trả về ["Alice", "Bob", "cc@example.com"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-02` | Phân hoạch | to_speakers: P2; record.to: P1 ("") | to_speakers=[Alice], record.to="" | value_to_recipients(record) | Trả về ["Alice"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-03` | Phân hoạch | to_speakers: P1 ([]); record.to: P2 | to_speakers=[], record.to="only@example.com" | value_to_recipients(record) | Trả về ["only@example.com"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-04` | Phân hoạch | to_speakers: P1 ([]); record.to: P1 (None) | to_speakers=[], record.to=None | value_to_recipients(record) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-05` | Biên | len(to_speakers) = 0, len(record.to) = 0 ("") | to_speakers=[], record.to="" | value_to_recipients(record) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-06` | Cận biên | len(to_speakers) = 1, len(record.to) = 0 ("") | to_speakers=[Alice], record.to="" | value_to_recipients(record) | Trả về ["Alice"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-07` | Cận biên | len(to_speakers) = 0, len(record.to) = 1 ("a") | to_speakers=[], record.to="a" | value_to_recipients(record) | Trả về ["a"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-313-BB-08` | Cận biên | len(to_speakers) = 2, len(record.to) = 1 ("a") | to_speakers=[Alice, Bob], record.to="a" | value_to_recipients(record) | Trả về ["Alice", "Bob", "a"] | Đúng như kết quả mong đợi | **Pass** |
