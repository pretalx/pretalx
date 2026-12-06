### V2-232 `SubmissionsEditView.get`
`cfp/views/user.py:539-549` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | request HTMX (`HX-Request: true`) hoặc request thường; header `HX-Target` bắt đầu bằng `"table-content"` hoặc khác |
| `*args, **kwargs` | tham số | tuple / dict | tham số định tuyến chuyển tiếp cho `super().get(...)` |
| `self.get_object`, `self.signup_table` | thuộc tính `self` | callable / object | đối tượng submission và bảng đăng ký để render partial khi HTMX khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `is_htmx(request)` đúng VÀ `get_htmx_target(request).startswith("table-content")` | Gán `self.object = self.get_object()`, render template `"common/includes/table.html#table-content"` với `{"table": self.signup_table}`, gắn header `HX-Push-Url = request.get_full_path()`, và trả về response |
| Không phải HTMX HOẶC `HX-Target` không bắt đầu bằng `"table-content"` | Gọi và trả về kết quả từ `super().get(request, *args, **kwargs)` |
