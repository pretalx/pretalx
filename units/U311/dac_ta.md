### U311 `event_uses_feedback`
`agenda/rules.py:87-90` · hàm (predicate quyền) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc `None` | không được dùng |
| `event` | tham số | `Event`, hoặc đối tượng có thuộc tính `event`, hoặc rỗng | có thuộc tính `event`; không có (dùng chính đối tượng); rỗng |
| cờ `use_feedback` | cấu hình | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Sự kiện xác định được là rỗng | Trả về chính giá trị rỗng đó (falsy) |
| Có sự kiện | Giá trị cờ `use_feedback` (True/False) |
