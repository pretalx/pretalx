# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-136` (`ScheduleViewSet.get_queryset`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleViewSet.get_queryset` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-136 `ScheduleViewSet.get_queryset`
`api/views/schedule.py:98-106` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` | `Event \| None` | `None`; hoặc đối tượng `Event` có `schedules` và `current_schedule` (`Schedule` có `.pk` hoặc `None`) |
| `self.queryset` | thuộc tính `self` | `QuerySet` | Tập truy vấn mặc định trả về khi `self.event` là `None` |
| `self.request.user.has_perm("schedule.orga_view_schedule", self.event)` | trạng thái `self.request` | `bool` | `True` (có quyền organiser xem mọi lịch) hoặc `False` (chỉ xem lịch hiện hành) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` là `None` (falsy) | Trả về `self.queryset` |
| `self.event` khác `None` và `has_perm("schedule.orga_view_schedule", self.event)` là `True` | Trả về `self.event.schedules.all()` |
| `self.event` khác `None`, `has_perm` là `False`, `current_schedule` khác `None` | Trả về `self.event.schedules.filter(pk=self.event.current_schedule.pk)` |
| `self.event` khác `None`, `has_perm` là `False`, `current_schedule` là `None` | Trả về `self.event.schedules.filter(pk=None)` |
