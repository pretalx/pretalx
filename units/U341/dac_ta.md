### U341 `render_markdown_plaintext`
`common/templatetags/rich_text.py:377-382` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str hoặc rỗng | rỗng / `None`; Markdown có định dạng; chuỗi thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `""` |
| Còn lại | Văn bản thuần sau khi render Markdown và bỏ mọi thẻ HTML, không có khoảng trắng đầu cuối |
