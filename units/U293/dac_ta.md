### U293 `ReviewAssignment.form_type`
`orga/views/review.py:822-827` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `direction` | request (GET) | str | thiếu / rỗng; `reviewer`; `submission`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `reviewer` / `submission` | Giá trị đó |
| Còn lại | `"reviewer"` |
