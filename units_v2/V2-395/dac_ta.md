### V2-395 `Submission.score_categories`
`submission/models/submission.py:626-633` · thuộc tính (`@cached_property`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.track` | thuộc tính `self` | `Track \| None` | `None` (bài nộp không gán track); đối tượng `Track` cụ thể |
| `self.event.score_categories` | thuộc tính `self` | `QuerySet / Manager` | tập các hạng mục chấm điểm của sự kiện hỗ trợ `.filter(...).order_by("id")` |

**Output**: `QuerySet`

| Điều kiện | Kết quả |
|---|---|
| `self.track` là `None` (falsy) | Gọi `self.event.score_categories.filter(Q(limit_tracks__isnull=True), active=True).order_by("id")` và trả về kết quả |
| `self.track` khác `None` (truthy) | Gọi `self.event.score_categories.filter(Q(limit_tracks__isnull=True) \| Q(limit_tracks__in=[track]), active=True).order_by("id")` và trả về kết quả |
