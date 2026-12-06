### V2-026 `BulkTagging.post`
`orga/views/review.py:408-450` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form tag (`tags`, `action`) | request | — | không hợp lệ; `action` = `add`; khác (xóa) |
| khóa `s-<mã>` = `on` | request (POST) | — | không có; có |
| bài theo mã | DB | — | trong phạm vi view / không |
| `next` hợp lệ | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form tag không hợp lệ | Thông báo lỗi; hiển thị lại trang |
| Không chọn bài | Cảnh báo "No proposals were selected."; hiển thị lại trang |
| `add` | Thêm tag cho các bài; "Added tags to <n> proposals." (nếu n > 0) |
| Khác | Gỡ tag khỏi các bài; "Removed tags from <n> proposals." (nếu n > 0) |
| Có `next` | Chuyển hướng tới `next` |
| Không | Hiển thị lại trang |
