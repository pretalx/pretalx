### U358 `RemoveSpeakerForm.__init__`
`orga/forms/submission.py:45-48` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_delete_profile` | tham số | bool | True; False (mặc định) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| False | Form không có trường `delete_profile` |
| True | Form giữ trường `delete_profile` |
