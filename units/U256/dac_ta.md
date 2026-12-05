### U256 `_build_datetime`
`submission/interfaces/forms/question.py:193-210` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question.min_datetime`, `question.max_datetime` | tham số | datetime hoặc `None` | có; không (từng cái) |
| `initial` | tham số | str ISO hoặc rỗng | rỗng; có |

**Output**: `DateTimeField`

| Điều kiện | Kết quả |
|---|---|
| Có `min_datetime` | Widget có `min` (ISO) và trường có validator giới hạn dưới |
| Có `max_datetime` | Widget có `max` (ISO) và trường có validator giới hạn trên |
| Có `initial` | Giá trị đầu chuyển sang múi giờ sự kiện |
| Không | Giá trị đầu `None` |
