### U303 `TalkSlot.signup_status`
`schedule/models/slot.py:200-206` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giá trị annotate | self | str hoặc thiếu | có; thiếu |
| bài của slot | DB | — | có; không |

**Output**: str hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Có giá trị annotate | Giá trị đó |
| Không có bài | `None` |
| Còn lại | Trạng thái đăng ký của bài |
