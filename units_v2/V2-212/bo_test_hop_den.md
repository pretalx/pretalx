# Kiểm thử Hộp đen hợp nhất — V2-212 (`ReviewWriteSerializer.validate_submission`)

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_212_ReviewWriteSerializer_validate_submission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (kết hợp trạng thái self.event.reviews và self.context["request"].user) | P1: bài nộp chưa được request.user đánh giá trong self.event (exists() == False) | P2: bài nộp đã được request.user đánh giá trong self.event (exists() == True) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-212-BB-01` | Phân hoạch | value: P1 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về False | validate_submission(self_stub, sub1) | Trả về sub1 (không lỗi) | **Đúng như kết quả mong đợi** |
| `V2-212-BB-02` | Phân hoạch | value: P2 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về True | validate_submission(self_stub, sub1) | Ném ValidationError("You have already reviewed this submission.") | **Đúng như kết quả mong đợi** |
