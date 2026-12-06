# Kiểm thử Hộp đen hợp nhất — V2-332 (`EventDashboardView.reviews_missing`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_332_EventDashboardView_reviews_missing.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Người dùng hiện tại (self.request.user) | P1: thuộc ít nhất 1 nhóm phản biện trong sự kiện; P2: không thuộc nhóm phản biện nào trong sự kiện | Không có |
| Sự kiện hiện tại (self.request.event) | P1: có sự kiện hợp lệ | Không có |
| Số bài chưa đánh giá (unreviewed_submissions_for_user) | P1: có bài chưa đánh giá (lớn hơn 0); P2: không còn bài chưa đánh giá (bằng 0) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-332-BB-01` | Phân hoạch | Vai trò reviewer: P1 (không phải reviewer) | user_reviewer_teams_in_event trả [] | view.reviews_missing | Trả về 0, không gọi unreviewed_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-02` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P1 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 5 | view.reviews_missing | Trả về 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-03` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P2 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 0 | view.reviews_missing | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
