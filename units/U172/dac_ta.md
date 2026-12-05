### U172 `TalkList.post`
`orga/views/schedule.py:311-338` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | JSON | str ISO hoặc thiếu | thiếu (dùng giờ bắt đầu sự kiện); có |
| `end`, `duration` | JSON | str ISO, số | thiếu; có |
| `room` | JSON | id hoặc `{id}` | thiếu; phòng hiển thị; phòng ẩn / không tồn tại |
| `slot_type`, `title` | JSON | str | thiếu (`break`); có |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| Không có phòng hợp lệ | 400 `{"error": "Room unavailable."}` |
| Còn lại | Tạo slot trong lịch nháp với loại, phòng, giờ, mô tả = `title`; đưa tác vụ cập nhật thay đổi lịch vào hàng đợi; trả dữ liệu slot |
