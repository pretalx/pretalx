# Bộ kiểm thử Hộp đen hợp nhất — V2-212 (`ReviewWriteSerializer.validate_submission`)

- **File nguồn:** `src/pretalx/api/serializers/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_212_ReviewWriteSerializer_validate_submission.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value (kết hợp trạng thái self.event.reviews và self.context["request"].user)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value (kết hợp trạng thái self.event.reviews và self.context["request"].user)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: bài nộp chưa được request.user đánh giá trong self.event (exists() == False) | P2: bài nộp đã được request.user đánh giá trong self.event (exists() == True) → ValidationError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-212-BB-01` | Phân hoạch | value: P1 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về False | validate_submission(self_stub, sub1) | Trả về sub1 (không lỗi) | **Đúng như kết quả mong đợi** |
| `V2-212-BB-02` | Phân hoạch | value: P2 | self.event.reviews.filter(user=u1 | submission=sub1).exists() trả về True | validate_submission(self_stub, sub1) | Ném ValidationError("You have already reviewed this submission.") | **Đúng như kết quả mong đợi** |
