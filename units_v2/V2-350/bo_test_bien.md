# V2-350 · `SubmissionViewMixin.submission_comment_count` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_350_SubmissionViewMixin_submission_comment_count.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.submission.pk``, ``self.submission.comments.count()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.submission``, ``get_feature_flag("use_submission_comments")``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.submission.pk`` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `pk = 0` (biên), `pk = 1` (cận biên) | Xét biên mạnh (OFAT) |
| ``self.submission.comments.count()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `count = 0` (biên), `count = 1` (cận biên) | Xét biên mạnh (OFAT) |
| ``self.submission`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``get_feature_flag("use_submission_comments")`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-350-BB-05 | Biên | `self.submission.pk = 0` | `use_submission_comments = True`, `comments.count() = 3` | `submission.pk = 0` | Trả về `None` (không gọi `comments.count()`) | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-06 | Cận biên | `self.submission.pk = 1` | `use_submission_comments = True`, `comments.count() = 3` | `submission.pk = 1` | Trả về `3` | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-07 | Biên | `comments.count() = 0` | `submission.pk = 1`, `use_submission_comments = True` | `comments.count() = 0` | Trả về `0` (không phải `None`) | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-08 | Cận biên | `comments.count() = 1` | `submission.pk = 1`, `use_submission_comments = True` | `comments.count() = 1` | Trả về `1` | Đúng như kết quả mong đợi | Pass |
