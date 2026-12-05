### U149 `CfPFormMixin._update_cfp_texts`
`cfp/forms.py:77-90` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_name` | tham số | str | trường có trong form; không có |
| `self.field_configuration` | self | dict tên trường → cấu hình, hoặc rỗng | rỗng; có nhưng không có mục cho trường; có mục cho trường |
| `help_text` trong cấu hình | cấu hình | str | rỗng; có giá trị |
| `label` trong cấu hình | cấu hình | str | rỗng; có giá trị |
| `field.added_help_text` | self | str | không có; có (ví dụ câu giới hạn độ dài) |

**Output** (thuộc tính của trường)

| Điều kiện | Kết quả |
|---|---|
| Trường không có trong form, hoặc không có cấu hình | Không thay đổi gì |
| Cấu hình không có `help_text` | `original_help_text` = `""`; `help_text` giữ nguyên |
| Cấu hình có `help_text` | `original_help_text` = help text cấu hình; `help_text` = help text cấu hình + " " + `added_help_text`, dạng rich text |
| Cấu hình có `label` khác rỗng | `label` của trường được thay bằng nhãn cấu hình |
