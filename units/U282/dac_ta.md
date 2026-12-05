### U282 `EventWizardOrganiserForm.submitted_organiser`
`event/interfaces/forms/event.py:503-512` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trạng thái form | self | — | chưa gửi (unbound); đã gửi |
| giá trị `organiser` gửi lên | request (dữ liệu form) | str | id tổ chức hợp lệ trong lựa chọn; không hợp lệ / rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form chưa gửi | `None` |
| Giá trị hợp lệ | Đối tượng `Organiser` |
| Không hợp lệ | `None` |
