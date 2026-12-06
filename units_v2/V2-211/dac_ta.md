### V2-211 `DocumentedI18nField.to_representation`
`api/serializers/mixins.py:32-36` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.parent` / `self.parent.context` | self | object / `dict` / `None` | `context` có `"override_locale"` truthy; `context` không có hoặc `"override_locale"` falsy; `self.parent` là `None` hoặc không có `context` |
| `value` | tham số | `Any` | chuỗi / `LazyI18nString` / đối tượng có thể chuyển đổi qua `str(value)` |

**Output**: `str` hoặc kết quả từ `I18nField.to_representation(value)`

| Điều kiện | Kết quả |
|---|---|
| `context.get("override_locale")` là truthy | Trả về `str(value)` |
| `context.get("override_locale")` là falsy hoặc không có `context` | Ủy quyền trả về `super().to_representation(value)` |
