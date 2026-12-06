### V2-242 `ReadOnlyFlag.clean`
`common/forms/mixins.py:35-38` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.read_only` | thuộc tính `self` | bool | `True` (form chỉ đọc); `False` (form cho phép chỉnh sửa) |
| `super().clean()` | phương thức lớp cha | callable | dữ liệu đã làm sạch từ lớp form cha |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.read_only` là `True` | Ném `forms.ValidationError` với thông điệp `"You are trying to change read-only data."` (không gọi `super().clean()`) |
| `self.read_only` là `False` | Gọi và trả về kết quả từ `super().clean()` |
