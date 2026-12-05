### U064 `QuestionView.form_valid`
`orga/views/cfp.py:415-462` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi | form | `Question` | tạo mới; sửa |
| `variant` | form | str | `choices` / `multiple_choice`; khác |
| `options` (file lựa chọn) | form | file hoặc rỗng | có; không |
| formset lựa chọn | self | formset | không đổi; có dòng thay đổi; hợp lệ / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Biến thể có lựa chọn, có file lựa chọn và có dòng lựa chọn thay đổi | Thông báo "You cannot change the options and upload an option file at the same time."; hiển thị lại form |
| Biến thể có lựa chọn, không có file, formset không hợp lệ | Hiển thị lại form |
| Còn lại | Lưu câu hỏi (gắn sự kiện) |
| Biến thể có lựa chọn, không có file | Lưu thêm các lựa chọn từ formset |
| Tạo mới | Ghi nhật ký `.create` |
| Sửa | Ghi nhật ký `.update` kèm dữ liệu cũ và mới |
