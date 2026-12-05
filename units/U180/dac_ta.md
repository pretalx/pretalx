### U180 `SubmissionSerializer.get_tags`
`api/serializers/submission.py:268-277` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj.tags` | DB | list `Tag` | rỗng; có tag công khai; có tag nội bộ |
| `context["public_tags"]` | self (context) | bool, mặc định True | True; False |
| tham số `expand` có `tags` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `public_tags` = True | Chỉ lấy các tag công khai |
| `public_tags` = False | Lấy mọi tag |
| Không mở rộng `tags` | Danh sách pk của các tag được lấy |
| Có mở rộng `tags` | Dữ liệu serialize của các tag được lấy |
