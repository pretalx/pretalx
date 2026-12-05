### U218 `SubmissionContent._formset`
`orga/views/submission.py:575-596` · thuộc tính (cached) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tài nguyên được bật | self | bool | True; False |
| phương thức request | request | str | `POST`; khác |
| `self.submission` | self | `Submission` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tài nguyên không bật | `None` |
| Còn lại | Formset tài nguyên (prefix `resource`, cho phép xóa, không có form trống) |
| — POST | Gắn dữ liệu và file POST |
| — Có bài | Danh sách tài nguyên của bài; không có bài thì rỗng |
