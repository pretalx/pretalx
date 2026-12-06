# Kiểm thử Hộp đen hợp nhất — V2-120 (`ReviewSubmission.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_120_ReviewSubmission_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.qform.is_valid() | Q1: True | Q2: False (vd thiếu câu trả lời bắt buộc) |
| Self.tags_form | T1: None (event không có tag / reviewer không được tag); T2: form hợp lệ | T3: form không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-120-BB-01` | Phân hoạch | qform.is_valid: Q1; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E không có tag nào | POST hợp lệ | Review được lưu; qform.review == form.instance; Answer của Q1 gắn review được lưu; trả redirect (302) tới success url | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-02` | Phân hoạch | qform.is_valid: Q1; tags_form: T2 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag T, U là orga | POST hợp lệ, tags=[T] | Review lưu; ABC.tags chứa T; 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-03` | Phân hoạch | qform.is_valid: Q2; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); reviewer question bắt buộc Q1; E không có tag nào | POST không có câu trả lời Q1 | message error error_saving_changes; trả form_invalid (200); không tạo Review, không lưu answer | Đúng như kết quả mong đợi | **Pass** |
| `V2-120-BB-04` | Phân hoạch | qform.is_valid: Q1; tags_form: T3 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag, U là orga | POST trả lời Q1 đầy đủ, tags=[id không tồn tại] | message error error_saving_changes; 200; không tạo Review | Đúng như kết quả mong đợi | **Pass** |
