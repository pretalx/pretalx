### U357 `ReviewAssignImportForm.clean_import_file`
`orga/forms/review.py:243-249` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| file tải lên | form | file | JSON hợp lệ; không phải JSON; không phải UTF-8 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| JSON hợp lệ | Dữ liệu đã đọc |
| Còn lại | `ValidationError` với thông điệp lỗi JSON của form |
