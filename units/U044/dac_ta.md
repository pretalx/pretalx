### U044 `ProfilePictureWidget.get_context`
`common/forms/widgets.py:747-786` · phương thức · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name`, `attrs` | tham số | str, dict | `attrs` có / không có `id` |
| `value` | tham số | dict `{action}` hoặc khác | không phải dict; `action` rỗng / `keep` / `upload`; `remove`; `select_<pk>` (pk có / không có trong danh sách ảnh) |
| `self.stored_filename` | self | str hoặc rỗng | có file tạm đã tải lên; không |
| `self.is_required` | self | bool | True; False |
| danh sách ảnh | self | kết quả U071 | — |

**Output** (các khóa trong `context["widget"]`)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `widget_id` = `attrs["id"]` nếu có, ngược lại `name` |
| `action` rỗng / `keep` / `upload` | `action` = `"upload"` nếu có file tạm, ngược lại `"keep"` |
| `action` = `remove` | `current_picture` = `None` |
| `action` = `select_<pk>` và có ảnh khớp | `current_picture` = ảnh đó (`pk`, `url`, `thumbnail_url`); trong `other_pictures` chỉ ảnh đó có `is_current` = True |
| `action` = `select_<pk>` và không có ảnh khớp | Giữ nguyên danh sách ảnh |
| `action` = `upload` | `stored_filename` = tên file tạm; các trường hợp khác là `None` |
| Trường không bắt buộc và (có ảnh hiện tại hoặc có file tạm) | `can_remove` = True; ngược lại False |
| Luôn luôn | Có thêm `current_picture`, `other_pictures` |
