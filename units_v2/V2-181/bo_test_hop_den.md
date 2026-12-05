# Kiểm thử Hộp đen hợp nhất — V2-181 (`ReviewViewMixin.read_only`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_181_ReviewViewMixin_read_only.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-181-BB-01` | Phân hoạch yếu | is_speaker: P1 (True) | User là diễn giả của submission | exists()=True | Trả về True, không gọi has_perm | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-02` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P1 (True) | Review đã lưu (adding=False), user có quyền update_review | exists()=False, object._state.adding=False, has_perm=True | Trả về False, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-03` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P2 (False) | Review đã lưu (adding=False), user không có quyền update_review | exists()=False, object._state.adding=False, has_perm=False | Trả về True, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-04` | Phân hoạch yếu | is_speaker: P2; object: P2 (None); has_perm: P1 (True) | Chưa có review (object=None, get_object()=None), user có quyền review_submission | exists()=False, object=None, has_perm=True | Trả về False, gọi has_perm("submission.review_submission", submission) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-05` | Phân hoạch yếu | is_speaker: P2; object: P2 (adding=True); has_perm: P2 (False) | Review mới chưa lưu (adding=True), user không có quyền review_submission | exists()=False, object._state.adding=True, has_perm=False | Trả về True, gọi has_perm("submission.review_submission", review) | Đúng như kết quả mong đợi | **Pass** |
