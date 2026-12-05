### U378 `SpeakerDetail.mails`
`orga/views/speaker.py:160-170` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_view_history` | self | bool | True; False |
| thư của sự kiện | DB | QuerySet | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không xem lịch sử | QuerySet rỗng |
| Còn lại | Thư đã gửi tới diễn giả này, không trùng, mới gửi trước |
