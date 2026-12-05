# V2-398 · `can_view_reviews` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 133–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_398_can_view_reviews.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `can_view_all_reviews(user, obj)` | P1: `True` (được xem tất cả review); P2: `False` | | không có biên số – chỉ phân hoạch (`bool`) |
| `obj.event.active_review_phase` | P1: `None`; P2: `can_see_other_reviews == "after_review"`; P3: `can_see_other_reviews != "after_review"` (vd. `"never"`) | | không có biên số – chỉ phân hoạch |
| `submission.reviews.filter(user=user).exists()` | P1: `True` (người dùng đã viết review); P2: `False` (chưa viết review) | | không có biên số – chỉ phân hoạch (`bool`) |
| `obj` | P1: đối tượng submission trực tiếp; P2: đối tượng bọc có `.submission` | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-398-BB-01 | `can_view_all_reviews`: P1 | `can_view_all_reviews` stub trả về `True` | `can_view_reviews(user, obj)` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-398-BB-02 | `can_view_all_reviews`: P2; `phase`: P1 | `can_view_all_reviews` trả về `False` | `obj.event.active_review_phase=None` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-398-BB-03 | `can_view_all_reviews`: P2; `phase`: P3; `exists`: P1 | `can_view_all_reviews` trả về `False` | `phase.can_see_other_reviews="never"`, `exists=True` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-398-BB-04 | `can_view_all_reviews`: P2; `phase`: P2; `exists`: P2 | `can_view_all_reviews` trả về `False` | `phase.can_see_other_reviews="after_review"`, `exists=False` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-398-BB-05 | `can_view_all_reviews`: P2; `phase`: P2; `exists`: P1; `obj`: P1 | `can_view_all_reviews` trả về `False` | `phase.can_see_other_reviews="after_review"`, `exists=True`, `obj` là submission | `True` | Đúng như kết quả mong đợi | Pass |
| V2-398-BB-06 | `can_view_all_reviews`: P2; `phase`: P2; `exists`: P1; `obj`: P2 | `can_view_all_reviews` trả về `False` | `wrapper` có `.event` và `.submission` với `exists=True` | `True` | Đúng như kết quả mong đợi | Pass |
