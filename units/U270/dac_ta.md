### U270 `DateTimeField.to_python`
`common/forms/fields.py:377-386` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str hoặc datetime | rỗng; ngày giờ hợp lệ; ngày giờ hợp lệ nhưng đổi sang UTC bị tràn (ví dụ năm 1 hoặc năm 9999 ở múi giờ lệch); chuỗi sai định dạng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `None` |
| Chuỗi sai định dạng | `ValidationError` (của trường datetime mặc định) |
| Đổi sang UTC bị tràn | `ValidationError` mã `invalid` |
| Hợp lệ | Đối tượng `datetime` |
