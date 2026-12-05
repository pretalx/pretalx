### U211 `apply_date_edit`
`event/domain/event.py:361-391` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | ngày mới |
| `old_event` | tham số | `Event` | ngày cũ |
| lịch WIP | DB | — | có / không có slot đã xếp giờ |
| quan hệ ngày cũ / mới | — | — | dời cả hai đầu; chỉ đổi một đầu; dài hơn; ngắn hơn; không đổi |

**Output** (thay đổi lịch WIP)

| Điều kiện | Kết quả |
|---|---|
| Không có slot đã xếp giờ | Không làm gì |
| Cả ngày bắt đầu và kết thúc đều đổi | Dời mọi slot theo độ lệch ngày bắt đầu |
| Khoảng ngày mới ngắn hơn | Slot có ngày bắt đầu ngoài khoảng mới bị bỏ xếp lịch (giờ và phòng = `None`); lịch rảnh ngoài khoảng mới bị xóa |
| Dài hơn hoặc bằng, chỉ đổi một đầu | Không làm gì |
