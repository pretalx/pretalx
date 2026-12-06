# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-040` (`User.get_events_with_any_permission`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/user.py`

Dưới đây là đặc tả Input / Output của unit `User.get_events_with_any_permission` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-040 `User.get_events_with_any_permission`
`person/models/user.py:289-311` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.is_administrator` | `self` | `bool` | `True`, `False` |
| `self._prefetched_objects_cache` | `self` | `dict` / không có thuộc tính | chứa khóa `"teams"` hoặc không chứa khóa `"teams"` |
| `self.teams` | `self` | Manager / QuerySet[Team] | danh sách team; mỗi team có `all_events` (`bool`), `organiser.events.all()`, `limit_events.all()` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.is_administrator == True` | Trả về `Event.objects.all()` |
| `is_administrator == False` và `"teams"` có trong `_prefetched_objects_cache` | Gom các event từ `team.organiser.events.all()` (khi `team.all_events=True`) và `team.limit_events.all()` (khi `team.all_events=False`), khử trùng lặp theo `event.pk`, trả về `events.values()` |
| `is_administrator == False` và `"teams"` không có trong `_prefetched_objects_cache` | Trả về `Event.objects.filter(Q(organiser_id__in=...) \| Q(id__in=...))` |
