### U310 `validate_speakers_within_limit`
`submission/validators/speaker.py:11-35` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `max_speakers` của CfP | DB | int hoặc `None` | `None` (dùng mặc định); có |
| `current`, `pending`, `additional` | tham số | int | tổng < giới hạn; = giới hạn; > giới hạn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tổng > giới hạn | `ValidationError` "This would exceed the maximum of <max> speakers per proposal. Currently: <current> speaker(s) and <pending> pending invitation(s)." |
| Còn lại | `None` |
