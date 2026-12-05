### U160 `Button.__init__`
`common/ui.py:23-55` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `label`, `color`, `size`, `_type` | tham số | str | rỗng (dùng mặc định của lớp); có |
| `icon` | tham số | str hoặc `None` | `None`; `""`; có |
| `name`, `value`, `extra_classes`, `_id` | tham số | — | bất kỳ |

**Output** (thuộc tính của nút)

| Điều kiện | Kết quả |
|---|---|
| `label` / `color` / `size` / `_type` khác rỗng | Dùng giá trị truyền vào |
| Rỗng | Dùng mặc định của lớp |
| `icon` khác rỗng | Dùng `icon` |
| `icon` = `""` | Dùng icon mặc định của lớp |
| `icon` = `None` | `None` (không có icon) |
| Luôn luôn | `name`, `value`, `extra_classes`, `id` giữ nguyên; `template_context` liệt kê 9 khóa đưa vào template |
