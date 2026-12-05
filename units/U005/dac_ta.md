### U005 `_deserialize_changes`
`schedule/domain/changes.py:63-163` · hàm · CC 28

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `serialized` | tham số | dict (dạng của U081) | danh sách rỗng / có |
| mã bài | serialized | str hoặc `None` | có trong sự kiện; không có; `None` |
| id slot | serialized | int | tồn tại; không |
| id phòng cũ / mới | serialized | int hoặc `None` | có trong sự kiện; không; `None` |
| giờ cũ / mới | serialized | str ISO hoặc `None` | — |
| `event` | tham số | `Event` | — |

**Output**: dict thay đổi với đối tượng thật

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Giữ `count`, `action` |
| Slot mới / hủy tìm thấy | Đưa slot vào danh sách; gắn bài nếu tìm thấy theo mã |
| Slot mới / hủy không tìm thấy | Bỏ qua |
| Mục đổi có bài tìm thấy | `{submission, old_start, new_start (datetime hoặc None), old_room, new_room (Room hoặc None), new_info, new_slot (hoặc None)}` |
| Mục đổi không có bài | Bỏ qua |
