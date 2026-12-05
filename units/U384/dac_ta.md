### U384 `validate_username`
`person/models/user.py:63-69` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | văn bản thường (kể cả `<`, `>` đơn lẻ); có Markdown / HTML |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Render Markdown (bỏ `<p>`, giải mã thực thể) khác giá trị gốc | `ValidationError` "Your username must not contain HTML or other markup." |
| Còn lại | `None` |
