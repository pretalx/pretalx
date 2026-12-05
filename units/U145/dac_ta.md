### U145 `_signup_capacity_warnings`
`schedule/domain/warnings.py:138-168` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tính năng `attendee_signup` | DB | bool | tắt; bật |
| phòng / sức chứa phòng | DB | — | không có phòng; sức chứa rỗng / 0; có |
| bài yêu cầu đăng ký (annotate hoặc tính) | DB | bool | True; False |
| sức chứa đăng ký của bài | DB | int hoặc `None` | `None`; ≤ sức chứa phòng; > sức chứa phòng |

**Output**: list

| Điều kiện | Kết quả |
|---|---|
| Tính năng tắt, không có phòng, hoặc phòng không có sức chứa | `[]` |
| Bài không yêu cầu đăng ký | `[]` |
| Sức chứa đăng ký `None` hoặc ≤ sức chứa phòng | `[]` |
| Còn lại | `[{type: "signup_room_too_small", message: "Room "<tên>" has less space (<phòng>) than the session’s signup capacity (<bài>).", url}]` |
