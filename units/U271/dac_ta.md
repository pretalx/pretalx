### U271 `add_attribute`
`common/forms/widgets.py:28-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `attrs` | tham số | dict hoặc `None` | `None`; dict không có `attr`; dict có `attr` rỗng; dict có `attr` khác rỗng (có thể có khoảng trắng thừa) |
| `attr` | tham số | str | tên thuộc tính HTML, ví dụ `class` |
| `css_class` | tham số | str | lớp cần thêm |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `attrs` = `None`, hoặc `attr` chưa có hay rỗng | Dict có `attrs[attr]` = `css_class` |
| `attr` đã có giá trị | `attrs[attr]` = giá trị cũ (bỏ khoảng trắng đầu cuối) + " " + `css_class` |
| Luôn luôn | Trả về dict (chính dict truyền vào nếu không phải `None`) |
