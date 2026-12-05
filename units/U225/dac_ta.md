### U225 `ScheduleMixin.get_object`
`agenda/views/schedule.py:59-72` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.version` | self (từ URL) | str hoặc rỗng | rỗng; khớp một lịch (không phân biệt hoa thường); không khớp |
| `request.event.schedules` | DB | các lịch của sự kiện | — |
| `request.event.current_schedule` | DB | `Schedule` hoặc `None` | có; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `version` và tìm thấy lịch có phiên bản khớp | Lịch đó |
| `version` rỗng, không tìm thấy, hoặc truy vấn lỗi | Lịch hiện tại của sự kiện |
| Không có lịch nào theo hai cách trên | `None` |
| Trả về một lịch | Thuộc tính `event` của lịch được gán bằng `request.event` |
