### U197 `SubmissionOrgaForm.clean`
`submission/interfaces/forms/submission.py:474-499` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start`, `end` | form | datetime hoặc rỗng | thứ tự hợp lệ; `start > end` |
| `room` | form | `Room` hoặc rỗng | có; không |

**Output**: dữ liệu (các lỗi có thể đồng thời)

| Điều kiện | Kết quả |
|---|---|
| Thứ tự giờ không hợp lệ | Lỗi ở `end` |
| Có phòng, không có giờ bắt đầu | Lỗi "You cannot assign a room without setting the start time as well." ở `room` |
| Có giờ bắt đầu, không có phòng | Lỗi "You cannot set a start time without assigning the room as well." ở `start` |
| Còn lại | Không lỗi |
