### U349 `EventForm._init_attendee_signup_fields`
`event/interfaces/forms/event.py:250-268` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| loại bài của sự kiện | DB | QuerySet | có / không yêu cầu đăng ký khán giả |
| cờ `use_tracks` | DB | bool | True; False |
| track của sự kiện | DB | QuerySet | có / không yêu cầu đăng ký khán giả |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Trường loại bài: lựa chọn = loại bài của sự kiện; giá trị đầu = loại yêu cầu đăng ký |
| `use_tracks` = False | Bỏ trường track |
| True | Trường track: lựa chọn = track của sự kiện; giá trị đầu = track yêu cầu đăng ký |
