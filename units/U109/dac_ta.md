### U109 `_resolve_fonts`
`submission/interfaces/cards.py:165-201` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc `None` | `None`; có |
| font tiêu đề / văn bản của sự kiện | DB | str | rỗng; không có trong danh sách font; có |
| kiểu font đăng ký được | plugin | set | có / không `regular`, `bold`, `italic` |

**Output**: `(font tiêu đề, font văn bản, font nghiêng)`

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | `("Titillium-Bold", "Muli", "Muli-Italic")` |
| Font tiêu đề hợp lệ, đăng ký được `regular` | Tiêu đề = `<tên>`, hoặc `<tên>-Bold` nếu có `bold` |
| Font văn bản hợp lệ, đăng ký được `regular` | Văn bản = `<tên>`; nghiêng = `<tên>-Italic` nếu có `italic`, không thì `<tên>` |
| Còn lại | Giữ font mặc định tương ứng |
