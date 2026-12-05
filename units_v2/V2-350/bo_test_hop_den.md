# Bộ kiểm thử Hộp đen hợp nhất — V2-350 (`SubmissionViewMixin.submission_comment_count`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_350_SubmissionViewMixin_submission_comment_count.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.submission.pk` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `pk = 0` (biên), `pk = 1` (cận biên).
  - `self.submission.comments.count()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `count = 0` (biên), `count = 1` (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.submission`, `get_feature_flag("use_submission_comments")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.submission` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đối tượng tồn tại (truthy); P2: None → trả về None | Không có | Không có biên số – chỉ phân hoạch |
| `self.submission.pk` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: pk > 0 (truthy); P2: None hoặc 0 (falsy) → trả về None | Không có | `pk = 0` (biên), `pk = 1` (cận biên) |
| `get_feature_flag("use_submission_comments")` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False → trả về None | Không có | Không có biên số – chỉ phân hoạch |
| `self.submission.comments.count()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: count >= 0 (vd 5) | Không có | `count = 0` (biên), `count = 1` (cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-350-BB-01` | Phân hoạch | submission: P1; pk: P1; flag: P1 (True); count: P1 (5) | submission.pk = 42, comments.count() = 5, use_submission_comments = True | view.submission_comment_count | 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-02` | Phân hoạch | submission: P2 (None) | self.submission = None, use_submission_comments = True | view.submission_comment_count | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-03` | Phân hoạch | submission: P1; pk: P2 (None) | submission.pk = None, use_submission_comments = True | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-04` | Phân hoạch | submission: P1; pk: P1; flag: P2 (False) | submission.pk = 42, use_submission_comments = False | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-05` | Biên | self.submission.pk = 0 | use_submission_comments = True, comments.count() = 3 | submission.pk = 0 | Trả về None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-06` | Cận biên | self.submission.pk = 1 | use_submission_comments = True, comments.count() = 3 | submission.pk = 1 | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-07` | Biên | comments.count() = 0 | submission.pk = 1, use_submission_comments = True | comments.count() = 0 | Trả về 0 (không phải None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-08` | Cận biên | comments.count() = 1 | submission.pk = 1, use_submission_comments = True | comments.count() = 1 | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |
