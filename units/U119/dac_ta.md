### U119 `form_errors`
`common/templatetags/form_errors.py:27-52` · hàm (tag template) · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `*forms` | tham số | form, formset, hoặc list lồng nhau | đã hiển thị tóm tắt / chưa; formset; form thường |
| lỗi của mỗi form | tham số | — | lỗi chung; lỗi trường ẩn; lỗi trường thường |
| `fields` | tham số | bool | True; False |

**Output**: dict `{errors, field_errors}`

| Điều kiện | Kết quả |
|---|---|
| Form đã hiển thị tóm tắt | Bỏ qua |
| Luôn luôn | Mỗi form còn lại được đánh dấu đã hiển thị |
| Formset | `errors` nhận lỗi chung của formset |
| Form thường | `errors` nhận lỗi chung và lỗi các trường ẩn |
| `fields` = True | `field_errors` = các trường có lỗi của mọi form còn lại |
| `fields` = False | `field_errors` = `[]` |
