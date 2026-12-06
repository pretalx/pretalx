# Kiểm thử Hộp đen hợp nhất — V2-142 (`SubmissionConfirmView.dispatch`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_142_SubmissionConfirmView_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user | P1: đăng nhập | P2: anonymous |
| Quyền submission.is_speaker_submission | P1: có | P2: không |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-142-BB-01` | Phân hoạch | request.user: P1; quyền submission.is_speaker_submission: P1 | user đăng nhập là speaker của submission | GET trang confirm | Gọi super().dispatch → trang confirm | Đúng như kết quả mong đợi | **Pass** |
| `V2-142-BB-02` | Phân hoạch | request.user: P2 | - | GET confirm submission (anonymous) | Redirect tới trang login (get_login_redirect) | Đúng như kết quả mong đợi | **Pass** |
| `V2-142-BB-03` | Phân hoạch | request.user: P1; quyền submission.is_speaker_submission: P2 | user đăng nhập không là speaker của submission | GET trang confirm | Render 'cfp/event/user_submission_confirm_error.html' (200) | Đúng như kết quả mong đợi | **Pass** |
