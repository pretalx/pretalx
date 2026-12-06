# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-213` (`ReviewSerializer.to_representation`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewSerializer.to_representation` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
