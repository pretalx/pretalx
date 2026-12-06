### V2-120 `ReviewSubmission.form_valid`
`orga/views/review.py:679-691` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form câu hỏi | self | form | hợp lệ; không |
| form tag | self | form hoặc rỗng | không có; hợp lệ; không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form câu hỏi không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Có form tag không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Còn lại | Lưu review; lưu câu trả lời gắn với review; lưu tag nếu có form tag; kết quả của lớp cha |
