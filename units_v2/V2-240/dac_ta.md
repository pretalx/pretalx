### V2-240 `ProfilePictureField.has_changed`
`common/forms/fields.py:352-355` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `initial` | tham số | Any | giá trị ban đầu của ảnh đại diện (không dùng trong logic so sánh) |
| `data` | tham số | Any | không phải `dict` (`None`, `str`, `list`, ...); hoặc `dict` có khóa `"action"` mang giá trị `"keep"`, khác `"keep"` (vd. `"upload"`, `"delete"`, `"gravatar"`), hoặc không có khóa `"action"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` không phải là `dict` | `False` |
| `data` là `dict` và `data.get("action", "keep") == "keep"` (bao gồm thiếu khóa `"action"`) | `False` |
| `data` là `dict` và `data.get("action", "keep") != "keep"` | `True` |
