### U176 `TalkSlot.clean`
`schedule/models/slot.py:138-154` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start`, `end` | self | datetime hoặc `None` | trong khoảng sự kiện; ngoài; `start > end` |
| phòng | self | `Room` hoặc `None` | không có; hiển thị; ẩn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có lỗi | `ValidationError` dict theo trường (gộp tất cả): `start` / `end` ngoài sự kiện (U177); `end` thêm lỗi thứ tự giờ; `room` = lỗi "phòng bị ẩn" |
| Không lỗi | `None` |
