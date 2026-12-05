### U217 `ScheduleAvailabilities.get`
`orga/views/schedule.py:358-371` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phòng hiển thị | DB | list | rỗng; có |
| lịch rảnh của diễn giả theo bài trong lịch nháp | DB | dict | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | JSON `{"talks": {id bài: [khoảng rảnh]}, "rooms": {id phòng: [khoảng rảnh]}}` (dạng rút gọn) |
