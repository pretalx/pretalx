### U390 `talks_for_event`
`submission/domain/queries/submission.py:178-185` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | có; không |

**Output**: QuerySet bài

| Điều kiện | Kết quả |
|---|---|
| Có lịch hiện tại | Bài có slot trong lịch đó (kèm diễn giả đã sắp) |
| Không | Rỗng |
