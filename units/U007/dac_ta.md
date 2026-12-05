### U007 `form_media`
`common/templatetags/form_media.py:32-93` · hàm (tag template) · CC 26

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| khóa `__form_media_only_once` | ngữ cảnh | bool | đã có (tag đã chạy); chưa |
| các mục trong ngữ cảnh | ngữ cảnh | — | formset (có form / rỗng); form; `Media`; list/set form (tên `extra_forms` / tên khác); list rỗng; list phần tử không phải form; giá trị khác |
| `always_base` | tham số | bool | True; False |
| `table_media` | tham số | bool | True; False |
| `table`, `filterset` | ngữ cảnh | — | có / không; bảng có `filterset`, `configuration_form`, `exportable` |
| `extra_js`, `extra_css` | tham số | str phẩy ngăn cách hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tag đã chạy trong ngữ cảnh | `""` |
| Còn lại | `forms.Media` gộp; đánh dấu ngữ cảnh đã chạy |
| Formset có form | Cộng media của form đầu, thêm media chuẩn của form và formset |
| Formset rỗng | Cộng media của form mẫu (lỗi bị bỏ qua), thêm media chuẩn |
| Form / `Media` | Cộng media |
| List form tên `extra_forms` | Cộng media mọi form trong list |
| List form tên khác | Cộng media của phần tử đầu |
| `always_base`, hoặc media có JS / CSS | Thêm media form chuẩn vào đầu |
| `table_media` và có `filterset` (ngữ cảnh hoặc bảng) | Cộng media bộ lọc |
| `table_media` và có bảng | Cộng media bảng; media form cấu hình nếu có; media form xuất và form cột nếu bảng xuất được |
| `extra_js` | Mỗi file thêm thành script `defer` |
| `extra_css` | Mỗi file thêm vào nhóm CSS `all` |
