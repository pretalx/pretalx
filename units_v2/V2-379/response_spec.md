# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-379` (`annotate_assigned_reviews`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/submission.py`

Dưới đây là đặc tả Input / Output của unit `annotate_assigned_reviews` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-379 `annotate_assigned_reviews`
`submission/domain/queries/submission.py:324-328` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | `QuerySet` | `queryset.query.annotations` đã chứa hoặc chưa chứa khóa `"is_assigned"` |
| `event` | tham số | `Event` | đối tượng sự kiện dùng để lọc `user.assigned_reviews` |
| `user` | tham số | `User` | người dùng có thuộc tính `assigned_reviews` hỗ trợ `.filter(event=..., pk=...)` |

**Output**: `QuerySet`

| Điều kiện | Kết quả |
|---|---|
| `"is_assigned"` đã có trong `queryset.query.annotations` | Trả về chính `queryset`, không gọi `user.assigned_reviews.filter` hay `queryset.annotate` |
| `"is_assigned"` chưa có trong `queryset.query.annotations` | Lọc `assigned = user.assigned_reviews.filter(event=event, pk=OuterRef("pk"))` và trả về `queryset.annotate(is_assigned=Exists(Subquery(assigned)))` |
