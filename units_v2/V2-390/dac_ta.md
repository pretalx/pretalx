### V2-390 `SubmissionQuerySet.with_current_slots`
`submission/models/submission.py:67-76` · phương thức · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event.current_schedule` | tham số `event` | `Schedule \| None` | `None` (chưa có lịch trình hiện tại); đối tượng lịch trình có `talks.select_related("room")` |

**Output**: `SubmissionQuerySet`

| Điều kiện | Kết quả |
|---|---|
| `event.current_schedule` là falsy (`None`) | Trả về chính `self`, không gọi `prefetch_related` |
| `event.current_schedule` khác `None` | Gọi `self.prefetch_related(models.Prefetch("slots", queryset=event.current_schedule.talks.select_related("room"), to_attr="_prefetched_current_slots"))` và trả về kết quả |
