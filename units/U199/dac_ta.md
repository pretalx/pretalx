### U199 `Submission.requires_signup`
`submission/models/submission.py:683-694` · thuộc tính (cached) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giá trị annotate | self | bool hoặc `None` | có; `None` |
| `attendee_signup_required` của bài | DB | bool hoặc `None` | True; False; `None` |
| track | DB | — | không có; có (yêu cầu / không) |
| loại bài | DB | — | chưa có; có (yêu cầu / không) |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giá trị annotate | Giá trị đó |
| Bài có giá trị riêng | Giá trị đó |
| Chưa có loại bài | Track yêu cầu đăng ký hay không |
| Còn lại | Track hoặc loại bài yêu cầu đăng ký |
