# V2-099 · `has_reviewer_access` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 156–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_099_has_reviewer_access.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user``, ``obj``, ``event.active_review_phase``, ``user.get_permissions_for_event(event)``, ``user.get_reviewer_tracks(event)``, ``obj.assigned_reviewers.all()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user` | P1: người dùng đã đăng nhập (`is_anonymous=False`) | P2: `None` hoặc `is_anonymous=True` → `False` | không có biên số – chỉ phân hoạch |
| `obj` | P1: trực tiếp có `.event` hợp lệ; P2: đối tượng bọc có `.submission` chứa `.event` hợp lệ | P3: `obj.event` là `None` hoặc ném `AttributeError`/`ObjectDoesNotExist` → `False` | không có biên số – chỉ phân hoạch |
| `event.active_review_phase` | P1: `proposal_visibility == "all"`; P2: `proposal_visibility == "assigned"` (khác `"all"`) | P3: `None` → `False` | không có biên số – chỉ phân hoạch |
| `user.get_permissions_for_event(event)` | P1: chứa `"is_reviewer"` | P2: không chứa `"is_reviewer"` → `False` | không có biên số – chỉ phân hoạch |
| `user.get_reviewer_tracks(event)` | P1: `None` (tất cả track → `True`); P2: tập chứa `obj.track_id` → `True`; P3: tập không chứa `obj.track_id` → `False` | — | không có biên số – chỉ phân hoạch |
| `obj.assigned_reviewers.all()` | P1: chứa `user` → `True`; P2: không chứa `user` → `False` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-099-BB-01 | `user`: P2 (`None` và `is_anonymous=True`) | `obj` hợp lệ | `has_reviewer_access(None, obj)` và `has_reviewer_access(anon_user, obj)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-02 | `user`: P1; `obj`: P3 (`event` ném `ObjectDoesNotExist` / `None`) | `obj` ném `ObjectDoesNotExist` hoặc `event=None` | `has_reviewer_access(user, obj)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-03 | `user`: P1; `active_review_phase`: P3 (`None`) | `event.active_review_phase=None`, `perms={"is_reviewer"}` | `has_reviewer_access(user, obj)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-04 | `user`: P1; `permissions`: P2 (không có `"is_reviewer"`) | `perms={"is_orga"}` | `has_reviewer_access(user, obj)` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-05 | `obj`: P2 (bọc `.submission`); `phase`: P1 (`"all"`); `reviewer_tracks`: P1 (`None`) | `wrapper.submission=sub`, `proposal_visibility="all"`, `reviewer_tracks=None` | `has_reviewer_access(user, wrapper)` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-06 | `phase`: P1 (`"all"`); `reviewer_tracks`: P2 (chứa `track_id`) & P3 (không chứa `track_id`) | `sub.track_id=3`, `reviewer_tracks=[3, 4]` / `[1, 2]` | `has_reviewer_access(user, sub)` | `True` khi `3 in [3, 4]`, `False` khi `3 not in [1, 2]` | Đúng như kết quả mong đợi | Pass |
| V2-099-BB-07 | `phase`: P2 (`"assigned"`); `assigned_reviewers`: P1 (có `user`) & P2 (không có `user`) | `proposal_visibility="assigned"` | `has_reviewer_access(user, sub)` | `True` khi `user` nằm trong `assigned_reviewers.all()`, ngược lại `False` | Đúng như kết quả mong đợi | Pass |
