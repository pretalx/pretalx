### V2-398 `can_view_reviews`
`submission/rules.py:133-142` · hàm (`@rules.predicate`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | người dùng cần kiểm tra quyền |
| `obj` | tham số | `Submission \| Any` | đối tượng có `event.active_review_phase` và là submission hoặc có thuộc tính `.submission` hỗ trợ `reviews.filter(user=user).exists()` |
| `can_view_all_reviews(user, obj)` | phụ thuộc cùng module | `bool` | `True` (có quyền xem mọi đánh giá); `False` (không có quyền xem toàn bộ) |

**Output**: `bool`

| Điều kiện | Kết quả |
|---|---|
| `can_view_all_reviews(user, obj)` là `True` | `True` |
| `can_view_all_reviews(user, obj)` là `False`, `obj.event.active_review_phase` tồn tại với `can_see_other_reviews == "after_review"`, và `submission.reviews.filter(user=user).exists()` là `True` | `True` |
| Các trường hợp còn lại (không có phase đang hoạt động, `can_see_other_reviews != "after_review"`, hoặc `user` chưa đánh giá submission) | `False` |
