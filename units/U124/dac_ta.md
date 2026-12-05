### U124 `QuestionOrgaForm._get_pending_option_count`
`submission/interfaces/forms/question.py:484-496` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi đã lưu | self | bool | có (đếm lựa chọn hiện có); chưa (0) |
| tệp lựa chọn tải lên | form | list | không có; có |
| `options_replace` | form | bool | True; False |
| formset lựa chọn | self | formset hoặc `None` | không có; không hợp lệ; hợp lệ (dòng có / không có nội dung, có / không đánh dấu xóa) |

**Output**: int

| Điều kiện | Kết quả |
|---|---|
| Có tải lên, thay thế | Số lựa chọn tải lên |
| Có tải lên, không thay thế | Số hiện có + số tải lên |
| Formset không có hoặc không hợp lệ | Số hiện có |
| Còn lại | Số dòng formset có nội dung và không bị xóa |
