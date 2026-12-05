### U321 `TeamViewSet.invite`
`api/views/team.py:100-121` · phương thức (action) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm theo URL | DB | `Team` | — |
| `request.data["email"]` | request | str | email hợp lệ; không hợp lệ hoặc thiếu; email đã có lời mời hoặc đã là thành viên |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Email không hợp lệ hoặc thiếu | HTTP 400 với lỗi theo trường |
| Không tạo được lời mời (ví dụ đã được mời) | HTTP 400 với thông báo lỗi đầu tiên |
| Còn lại | HTTP 201 với dữ liệu lời mời; lời mời được lưu và thư mời được gửi |
