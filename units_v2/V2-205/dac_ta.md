### V2-205 `ScheduleNoJsView.get_schedule_data`
`agenda/views/schedule.py:279-292` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.get_object()` | phương thức `self` | `Schedule` | có thuộc tính `version` (`str` khác rỗng cho lịch đã phát hành, hoặc `None`/`""` cho WIP) |
| `ScheduleData(...).data` | phụ thuộc ngoài | `list[dict]` | danh sách ngày, mỗi ngày có khóa `"rooms"` là danh sách dict phòng (có hoặc không có khóa `"talks"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` rỗng | Trả về `{"data": []}` |
| `data` có ≥ 1 ngày với các phòng hợp lệ | Với mỗi ngày: xóa khóa `"rooms"`, gom toàn bộ talk từ các phòng, sắp xếp theo `talk_sort_key` `(talk.start, room.position nếu không None else room.id)`, gán vào `date["talks"]`, trả về `{"data": list(data)}` |
| `schedule.version` falsy vs truthy | Gọi `ScheduleData` với `with_accepted=True` (falsy) hoặc `with_accepted=False` (truthy), cùng `with_breaks=True, with_tags=True` |
| Phần tử ngày thiếu khóa `"rooms"` | Ném `KeyError` |
