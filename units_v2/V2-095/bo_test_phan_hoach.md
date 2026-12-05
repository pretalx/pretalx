# V2-095 · `submissions_for_reviewer` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 331–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_095_submissions_for_reviewer.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user.is_anonymous``, ``user.get_permissions_for_event(event)``, ``event.active_review_phase``, ``user.get_reviewer_tracks(event)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user.is_anonymous` | P1: `False` (đã đăng nhập); P2: `True` (ẩn danh → trả về `none()`) | — | không có biên số – bool |
| `user.get_permissions_for_event(event)` | P1: chứa `"is_reviewer"`; P2: không chứa `"is_reviewer"` → trả về `none()` | — | không có biên số – chỉ phân hoạch |
| `event.active_review_phase` | P1: `None` (dùng `event.submissions.none()`); P2: `proposal_visibility == "assigned"` → lọc `is_assigned__gte=1`; P3: `proposal_visibility == "all"` (khác `"assigned"`) | — | không có biên số – chỉ phân hoạch |
| `user.get_reviewer_tracks(event)` | P1: `None` (không lọc track); P2: danh sách track (lọc `track__in=reviewer_tracks`) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-095-BB-01 | `is_anonymous`: P2 (`True`) | `user.is_anonymous=True` | `submissions_for_reviewer(qs, event, user)` | Trả về `event.submissions.none()`, không gọi `queryset.exclude` | Đúng như kết quả mong đợi | Pass |
| V2-095-BB-02 | `is_anonymous`: P1; `permissions`: P2 (không có `"is_reviewer"`) | `perms={"is_orga"}` | `submissions_for_reviewer(qs, event, user)` | Trả về `event.submissions.none()`, không gọi `queryset.exclude` | Đúng như kết quả mong đợi | Pass |
| V2-095-BB-03 | `is_anonymous`: P1; `permissions`: P1; `active_review_phase`: P1 (`None`); `reviewer_tracks`: P1 (`None`) | `active_review_phase=None`, `reviewer_tracks=None` | `submissions_for_reviewer(qs, event, user)` | Chuyển sang `event.submissions.none()`, gọi `exclude(speakers__user=user)` và `annotate_assigned_reviews`, không gọi `filter` | Đúng như kết quả mong đợi | Pass |
| V2-095-BB-04 | `is_anonymous`: P1; `permissions`: P1; `active_review_phase`: P2 (`"assigned"`) | `phase.proposal_visibility="assigned"` | `submissions_for_reviewer(qs, event, user)` | Gọi `exclude(speakers__user=user)`, `annotate_assigned_reviews`, rồi `filter(is_assigned__gte=1)`; không gọi `get_reviewer_tracks` | Đúng như kết quả mong đợi | Pass |
| V2-095-BB-05 | `is_anonymous`: P1; `permissions`: P1; `active_review_phase`: P3 (`"all"`); `reviewer_tracks`: P2 (`[t1]`) | `phase.proposal_visibility="all"`, `reviewer_tracks=[t1]` | `submissions_for_reviewer(qs, event, user)` | Gọi `exclude(speakers__user=user)`, `annotate_assigned_reviews`, rồi `filter(track__in=[t1])` | Đúng như kết quả mong đợi | Pass |
| V2-095-BB-06 | `is_anonymous`: P1; `permissions`: P1; `active_review_phase`: P3 (`"all"`); `reviewer_tracks`: P1 (`None`) | `phase.proposal_visibility="all"`, `reviewer_tracks=None` | `submissions_for_reviewer(qs, event, user)` | Gọi `exclude(speakers__user=user)`, `annotate_assigned_reviews`, trả về queryset không gọi `filter` | Đúng như kết quả mong đợi | Pass |
