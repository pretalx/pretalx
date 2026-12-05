### U334 `TableSerializer.__init__`
`common/tables/export.py:47-49` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `options` | tham số | dict hoặc `None` | `None`; dict có khóa trùng / không trùng mặc định |

**Output** (trạng thái)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `self.event` = `event` |
| `options` = `None` | `self.options` = tùy chọn mặc định của sự kiện |
| Có `options` | `self.options` = mặc định, ghi đè bằng `options` ở khóa trùng |
