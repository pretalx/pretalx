# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-333` (`EventReviewSettings.get`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/event.py`

Dưới đây là đặc tả Input / Output của unit `EventReviewSettings.get` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-333 `EventReviewSettings.get`
`orga/views/event.py:337-346` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | HTMX request (`is_htmx(request) == True`) hoặc request thường (`False`); header target (`get_htmx_target(request)`) bắt đầu bằng `"table-content"` hoặc khác; có `get_full_path()` |
| `self.table` | thuộc tính `self` | `Table` | đối tượng bảng truyền vào ngữ cảnh render partial |
| `*args`, `**kwargs` | tham số | tuple, dict | tham số truyền tiếp cho `super().get` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `is_htmx(request)` đúng và `get_htmx_target(request).startswith("table-content")` | Render template `"common/includes/table.html#table-content"` với context `{"table": self.table}`, gán header `response["HX-Push-Url"] = request.get_full_path()` và trả về `response` |
| Không phải HTMX hoặc target không bắt đầu bằng `"table-content"` | Trả về kết quả của `super().get(request, *args, **kwargs)` |
