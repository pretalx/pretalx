# Bộ kiểm thử Hộp đen hợp nhất — V2-347 (`ReviewSubmissionDelete.action_object_name`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_347_ReviewSubmissionDelete_action_object_name.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.object`, `Quan hệ self.object.user vs self.request.user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.object` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Review tồn tại (truthy); P2: None → trả về "Your review" | Không có | không có biên số – chỉ phân hoạch |
| `Quan hệ self.object.user vs self.request.user` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: self.object.user != self.request.user → "{name}'s review"; P2: self.object.user == self.request.user → "Your review" | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-347-BB-01` | Phân hoạch | object: P1; user: P1 (!=) | review_user có get_display_name() -> "Alice", request_user là user khác | self.object = Review(user=review_user), self.request.user = request_user | "Alice's review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-02` | Phân hoạch | object: P1; user: P2 (==) | same_user dùng cho cả self.object.user và self.request.user | self.object = Review(user=same_user), self.request.user = same_user | "Your review" | Đúng như kết quả mong đợi | **Pass** |
| `V2-347-BB-03` | Phân hoạch | object: P2 (None) | self.object = None | self.object = None, self.request.user = user | "Your review" | Đúng như kết quả mong đợi | **Pass** |
