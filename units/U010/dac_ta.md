### U010 `change_row`
`common/templatetags/history.py:63-141` · hàm (tag template) · CC 25

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện | ngữ cảnh (request) | `Event` hoặc rỗng | có (dùng ngôn ngữ sự kiện); không (ngôn ngữ hiện tại) |
| `field` | tham số | str | tên trường |
| `change` | tham số | dict (U022) | có `question`; có `label`; có `old_display` / `new_display`; trường model / form là boolean; có lựa chọn; giá trị list / tuple; giá trị dict đa ngôn ngữ; giá trị khác; trường file |
| `log.content_object` | tham số | đối tượng | có / không có `get_<field>_display` |

**Output**: dict `{rows, field}`

| Điều kiện | Kết quả |
|---|---|
| Có câu hỏi | Nhãn = nội dung câu hỏi |
| Không câu hỏi | Nhãn = `label`, không có thì tên trường; viết hoa chữ đầu |
| Có `old_display` / `new_display` | Một dòng; giá trị hiển thị lấy từ đó (thiếu bên nào thì dùng giá trị thô) |
| Trường boolean | Một dòng; giá trị hiển thị dạng boolean |
| Có lựa chọn | Một dòng; giá trị hiển thị = nhãn của lựa chọn |
| Giá trị list / tuple | Một dòng; giá trị hiển thị dạng danh sách |
| Đối tượng có `get_<field>_display` | Một dòng; giá trị hiển thị theo hàm đó |
| Giá trị dict | Một dòng cho mỗi ngôn ngữ (hợp hai bên), có `language` và `diff_data`; bên không phải dict được gói vào ngôn ngữ duy nhất của bên kia hoặc ngôn ngữ hiện tại; dòng đầu có nhãn và `rowspan` = số ngôn ngữ |
| Hai dict đều rỗng | `IndexError` |
| Còn lại | Một dòng có `diff_data`; trường file thì `preformatted` = True và diff dạng định dạng sẵn, còn lại diff Markdown |
