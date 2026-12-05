### U142 `get_used_placeholders`
`mail/domain/placeholders.py:372-384` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | rỗng; chuỗi (có / không có `{tên}`); đối tượng có `data` (ví dụ chuỗi đa ngôn ngữ); dict ngôn ngữ → chuỗi; kiểu khác |

**Output**: tập tên placeholder

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `set()` |
| Chuỗi | Tên trong các cặp `{…}` (bỏ `{}` rỗng) |
| Đối tượng có `data` khác rỗng | Kết quả của `data` |
| Dict | Hợp kết quả của mọi giá trị |
| Còn lại | `set()` |
