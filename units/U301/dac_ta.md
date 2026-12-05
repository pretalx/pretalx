### U301 `SpeakerAvailabilityForm.save`
`person/interfaces/forms/profile.py:200-209` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| dữ liệu đã làm sạch | form | dict | chưa có / rỗng; có |
| trường `availabilities` | form | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu hoặc không có trường | `None` |
| Còn lại | Lưu lịch rảnh cho diễn giả; trả diễn giả |
