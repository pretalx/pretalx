# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-146` (`CssWidget.get_context`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `CssWidget.get_context` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-146 `CssWidget.get_context`
`common/forms/widgets.py:197-206` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | `str` | tên trường form |
| `value` | tham số | bất kỳ | giá trị widget truyền xuống `super().get_context` |
| `attrs` | tham số | `dict \| None` | có / không có khóa `"aria-invalid"`; có / không có khóa `"id"` (hoặc `"id": ""`) |
| `self.widgets_names` & `context["widget"]["subwidgets"]` | thuộc tính `self` / kết quả `super().get_context` | `list` | số lượng phần tử khớp nhau (0, 1, 2, ...) hoặc lệch nhau |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `"aria-invalid"` có trong `context["widget"]["attrs"]` | `context["widget"]["has_error"] = True`; ngược lại `False` |
| `widget_id = context["widget"]["attrs"].get("id")` là truthy | Cập nhật `subwidget["attrs"]["id"] = f"{widget_id}{suffix}"` cho từng cặp `(subwidget, suffix)` trong `zip(subwidgets, self.widgets_names, strict=True)` |
| `widget_id` falsy (`None` hoặc `""`) | Không cập nhật `id` của các `subwidgets` |
| `widget_id` truthy và độ dài `subwidgets != widgets_names` | Ném `ValueError` (từ `zip(..., strict=True)`) |
