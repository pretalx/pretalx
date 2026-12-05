# V2-350 · `SubmissionViewMixin.submission_comment_count` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_350_SubmissionViewMixin_submission_comment_count.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.submission.pk``, ``self.submission.comments.count()``, ``self.submission``, ``get_feature_flag("use_submission_comments")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.submission.pk``, ``self.submission.comments.count()``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.submission` | P1: đối tượng tồn tại (truthy); P2: `None` → trả về `None` | Không có | không có biên số – chỉ phân hoạch |
| `self.submission.pk` | P1: `pk > 0` (truthy); P2: `None` hoặc `0` (falsy) → trả về `None` | Không có | `pk = 0` (biên), `pk = 1` (cận biên) |
| `get_feature_flag("use_submission_comments")` | P1: `True`; P2: `False` → trả về `None` | Không có | không có biên số – chỉ phân hoạch |
| `self.submission.comments.count()` | P1: `count >= 0` (vd `5`) | Không có | `count = 0` (biên), `count = 1` (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-350-BB-01 | `submission`: P1; `pk`: P1; flag: P1 (`True`); `count`: P1 (`5`) | `submission.pk = 42`, `comments.count() = 5`, `use_submission_comments = True` | `view.submission_comment_count` | `5` | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-02 | `submission`: P2 (`None`) | `self.submission = None`, `use_submission_comments = True` | `view.submission_comment_count` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-03 | `submission`: P1; `pk`: P2 (`None`) | `submission.pk = None`, `use_submission_comments = True` | `view.submission_comment_count` | `None` (không gọi `comments.count()`) | Đúng như kết quả mong đợi | Pass |
| V2-350-BB-04 | `submission`: P1; `pk`: P1; flag: P2 (`False`) | `submission.pk = 42`, `use_submission_comments = False` | `view.submission_comment_count` | `None` (không gọi `comments.count()`) | Đúng như kết quả mong đợi | Pass |
