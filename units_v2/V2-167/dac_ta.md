### V2-167 `apply_timezone_edit`
`event/domain/event.py:408-421` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có `wip_schedule.talks` (0 hoặc ≥1 slot có `start != None`) và `event.tz` (`tzinfo` mới) |
| `old_event` | tham số | `Event` | có `old_event.tz` (`tzinfo` cũ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.wip_schedule.talks.filter(start__isnull=False).first()` là `None` (không có slot đã xếp lịch) | Trả về `None`, không gọi `_move_slots` |
| Có slot đã xếp lịch, chênh lệch giờ địa phương `delta = old_start - new_start == 0` (cùng múi giờ / cùng offset tại `first_slot.start`) | Trả về `None`, không gọi `_move_slots` |
| Có slot đã xếp lịch, `delta != 0` (đổi múi giờ làm thay đổi giờ địa phương hiển thị) | Gọi `_move_slots(event, delta, past=True)` và trả về `None` |
