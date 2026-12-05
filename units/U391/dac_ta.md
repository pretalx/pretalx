### U391 `recalculate_event_scores`
`submission/domain/review.py:47-51` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| review của `event` | DB | list | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có review | Không làm gì |
| Có | Điểm của mỗi review được tính lại |
