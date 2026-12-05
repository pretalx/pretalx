# Bộ kiểm thử Hộp đen hợp nhất — V2-181 (`ReviewViewMixin.read_only`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_181_ReviewViewMixin_read_only.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-181-BB-01` | Phân hoạch yếu | is_speaker: P1 (True) | User là diễn giả của submission | exists()=True | Trả về True, không gọi has_perm | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-02` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P1 (True) | Review đã lưu (adding=False), user có quyền update_review | exists()=False, object._state.adding=False, has_perm=True | Trả về False, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-03` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P2 (False) | Review đã lưu (adding=False), user không có quyền update_review | exists()=False, object._state.adding=False, has_perm=False | Trả về True, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-04` | Phân hoạch yếu | is_speaker: P2; object: P2 (None); has_perm: P1 (True) | Chưa có review (object=None, get_object()=None), user có quyền review_submission | exists()=False, object=None, has_perm=True | Trả về False, gọi has_perm("submission.review_submission", submission) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-05` | Phân hoạch yếu | is_speaker: P2; object: P2 (adding=True); has_perm: P2 (False) | Review mới chưa lưu (adding=True), user không có quyền review_submission | exists()=False, object._state.adding=True, has_perm=False | Trả về True, gọi has_perm("submission.review_submission", review) | Đúng như kết quả mong đợi | **Pass** |
