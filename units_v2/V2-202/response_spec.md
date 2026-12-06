# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-202` (`ScheduleFeed.get_object`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/feed.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleFeed.get_object` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-202 `ScheduleFeed.get_object`
`agenda/views/feed.py:18-21` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | có `request.event` và `request.user` với phương thức `has_perm("schedule.list_schedule", request.event)` trả về `True` hoặc `False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.user.has_perm("schedule.list_schedule", request.event)` là `True` | Trả về `request.event` |
| `request.user.has_perm("schedule.list_schedule", request.event)` là `False` | Ném `Http404` |
