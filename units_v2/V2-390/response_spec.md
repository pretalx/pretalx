# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-390` (`SubmissionQuerySet.with_current_slots`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionQuerySet.with_current_slots` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
