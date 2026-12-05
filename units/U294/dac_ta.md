### U294 `RoomHide.perform_action`
`orga/views/schedule.py:550-558` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phòng | self | `Room` | đang được dùng trong lịch; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang được dùng | Thông báo lỗi "phòng đang được dùng"; phòng không đổi |
| Còn lại | Ẩn phòng (ghi nhật ký người thực hiện); "The room has been hidden." |
