### U200 `validate_option_count`
`submission/validators/question.py:31-38` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | list hoặc rỗng | rỗng; có (kể cả trùng lặp) |
| `min_number`, `max_number` | tham số | int hoặc `None` | `None` / 0; có |

**Output** (số lựa chọn = số phần tử khác nhau)

| Điều kiện | Kết quả |
|---|---|
| Có min và số lựa chọn < min | `ValidationError` "<hướng dẫn U147> You selected <n> options." |
| Có max và số lựa chọn > max | `ValidationError` như trên |
| Còn lại (kể cả đúng bằng biên) | `None` |
