# Kiểm thử Hộp đen hợp nhất — V2-380 (`signed_up_submission_codes`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_380_signed_up_submission_codes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: True (người dùng ẩn danh); P2: False (người dùng đã đăng nhập) | — |
| Event | P1: đối tượng sự kiện hợp lệ | — |
| Danh sách mã từ signed_up_submissions_for_user(event | user) | P1: rỗng []; P2: có >= 1 mã đề xuất |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-380-BB-01` | Phân hoạch | user.is_anonymous: P1; event: P1 | signed_up_submissions_for_user được stub | signed_up_submission_codes(event, user(is_anonymous=True)) | set(), không gọi signed_up_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-02` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P1 | signed_up_submissions_for_user trả về danh sách rỗng [] | signed_up_submission_codes(event, user(is_anonymous=False)) | set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-03` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P2 | signed_up_submissions_for_user trả về ["ABC123", "XYZ789"] | signed_up_submission_codes(event, user(is_anonymous=False)) | {"ABC123", "XYZ789"} | Đúng như kết quả mong đợi | **Pass** |
