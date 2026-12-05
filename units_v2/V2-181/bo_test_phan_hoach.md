# V2-181 · `ReviewViewMixin.read_only` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 520–531)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_181_ReviewViewMixin_read_only.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``is_speaker` (`submission.speakers.filter(user=...).exists()`)`, `trạng thái `self.object``, ``self.request.user.has_perm(...)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `is_speaker` (`submission.speakers.filter(user=...).exists()`) | P1: `True` → luôn trả về `True`; P2: `False` → kiểm tra quyền | không có | không có biên số – `bool` chỉ phân hoạch |
| trạng thái `self.object` | P1: đã lưu (`self.object` truthy và `_state.adding=False`) → kiểm tra quyền `"submission.update_review"`; P2: chưa lưu (`self.object=None` hoặc `_state.adding=True`) → kiểm tra quyền `"submission.review_submission"` | không có | không có biên số – chỉ phân hoạch |
| `self.request.user.has_perm(...)` | P1: `True` → `read_only=False`; P2: `False` → `read_only=True` | không có | không có biên số – `bool` chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-181-BB-01 | `is_speaker`: P1 (`True`) | User là diễn giả của submission | `exists()=True` | Trả về `True`, không gọi `has_perm` | Đúng như kết quả mong đợi | Pass |
| V2-181-BB-02 | `is_speaker`: P2; `object`: P1 (đã lưu); `has_perm`: P1 (`True`) | Review đã lưu (`adding=False`), user có quyền `update_review` | `exists()=False`, `object._state.adding=False`, `has_perm=True` | Trả về `False`, gọi `has_perm("submission.update_review", review)` | Đúng như kết quả mong đợi | Pass |
| V2-181-BB-03 | `is_speaker`: P2; `object`: P1 (đã lưu); `has_perm`: P2 (`False`) | Review đã lưu (`adding=False`), user không có quyền `update_review` | `exists()=False`, `object._state.adding=False`, `has_perm=False` | Trả về `True`, gọi `has_perm("submission.update_review", review)` | Đúng như kết quả mong đợi | Pass |
| V2-181-BB-04 | `is_speaker`: P2; `object`: P2 (`None`); `has_perm`: P1 (`True`) | Chưa có review (`object=None`, `get_object()=None`), user có quyền `review_submission` | `exists()=False`, `object=None`, `has_perm=True` | Trả về `False`, gọi `has_perm("submission.review_submission", submission)` | Đúng như kết quả mong đợi | Pass |
| V2-181-BB-05 | `is_speaker`: P2; `object`: P2 (`adding=True`); `has_perm`: P2 (`False`) | Review mới chưa lưu (`adding=True`), user không có quyền `review_submission` | `exists()=False`, `object._state.adding=True`, `has_perm=False` | Trả về `True`, gọi `has_perm("submission.review_submission", review)` | Đúng như kết quả mong đợi | Pass |
