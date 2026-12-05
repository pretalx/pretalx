# Kiểm thử Hộp đen hợp nhất — V2-350 (`SubmissionViewMixin.submission_comment_count`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_350_SubmissionViewMixin_submission_comment_count.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.submission.pk | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | `pk = 0` (biên), `pk = 1` (cận biên) |
| Self.submission.comments.count() | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | `count = 0` (biên), `count = 1` (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.submission, Get_feature_flag("use_submission_comments").

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.submission | P1: đối tượng tồn tại (truthy); P2: None → trả về None | Không có |
| Self.submission.pk | P1: pk > 0 (truthy); P2: None hoặc 0 (falsy) → trả về None | Không có |
| Get_feature_flag("use_submission_comments") | P1: True; P2: False → trả về None | Không có |
| Self.submission.comments.count() | P1: count >= 0 (vd 5) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-350-BB-01` | Phân hoạch | submission: P1; pk: P1; flag: P1 (True); count: P1 (5) | submission.pk = 42, comments.count() = 5, use_submission_comments = True | view.submission_comment_count | 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-02` | Phân hoạch | submission: P2 (None) | self.submission = None, use_submission_comments = True | view.submission_comment_count | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-03` | Phân hoạch | submission: P1; pk: P2 (None) | submission.pk = None, use_submission_comments = True | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-04` | Phân hoạch | submission: P1; pk: P1; flag: P2 (False) | submission.pk = 42, use_submission_comments = False | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-05` | Biên | self.submission.pk = 0 | use_submission_comments = True, comments.count() = 3 | submission.pk = 0 | Trả về None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-06` | Cận biên | self.submission.pk = 1 | use_submission_comments = True, comments.count() = 3 | submission.pk = 1 | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-07` | Biên | comments.count() = 0 | submission.pk = 1, use_submission_comments = True | comments.count() = 0 | Trả về 0 (không phải None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-08` | Cận biên | comments.count() = 1 | submission.pk = 1, use_submission_comments = True | comments.count() = 1 | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |
