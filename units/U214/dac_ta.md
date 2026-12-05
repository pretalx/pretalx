### U214 `QuestionView.order_handler`
`orga/views/cfp.py:261-277` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| quyền cập nhật | self | bool | có; không |
| `target` | request (GET) | str | thuộc danh sách đối tượng; không |
| `order` | request (POST) | str | không có; hợp lệ; không phân tích được |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có quyền | Phản hồi từ chối quyền |
| `target` không hợp lệ | `Http404` |
| `order` không phân tích được | 400 "Invalid order parameter" |
| `order` hợp lệ | Sắp xếp lại câu hỏi của đối tượng theo thứ tự mới (ghi nhận người thực hiện); trả trang danh sách |
| Không có `order` | Trang danh sách |
