### V2-213 `ReviewSerializer.to_representation`
`api/serializers/review.py:163-167` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._hide_reviewer_identity` | self | `bool` | `True` (ẩn danh tính người đánh giá); `False` (hiển thị danh tính) |
| `instance` | tham số | `Review` (object) | đối tượng review được chuyển sang `super().to_representation(instance)` |

**Output**: `dict`

| Điều kiện | Kết quả |
|---|---|
| `self._hide_reviewer_identity` là `True` | Xóa khóa `"user"` khỏi `data` (nếu có) và trả về `data` |
| `self._hide_reviewer_identity` là `False` | Giữ nguyên `data` từ `super().to_representation(instance)` và trả về |
