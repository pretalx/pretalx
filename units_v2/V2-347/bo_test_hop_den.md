# Kiểm thử Hộp đen hợp nhất — V2-347 (`ReviewSubmissionDelete.action_object_name`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_347_ReviewSubmissionDelete_action_object_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: đối tượng Review tồn tại (truthy); P2: None → trả về "Your review" | Không có |
| Quan hệ self.object.user vs self.request.user | P1: self.object.user != self.request.user → "{name}'s review"; P2: self.object.user == self.request.user → "Your review" | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-347-BB-01` | Phân hoạch | object: P1; user: P1 (!=) | review_user có get_display_name() -> "Alice", request_user là user khác | self.object = Review(user=review_user), self.request.user = request_user | "Alice's review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-02` | Phân hoạch | object: P1; user: P2 (==) | same_user dùng cho cả self.object.user và self.request.user | self.object = Review(user=same_user), self.request.user = same_user | "Your review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-03` | Phân hoạch | object: P2 (None) | self.object = None | self.object = None, self.request.user = user | "Your review" | Đúng như kết quả mong đợi | **Pass** |
