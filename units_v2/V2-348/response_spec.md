# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-348` (`ReviewAssignment.form_invalid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewAssignment.form_invalid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-348 `ReviewAssignment.form_invalid`
`orga/views/review.py:924-936` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request` | trạng thái `self` | `HttpRequest` | request HTMX (`is_htmx(request) == True`) hoặc request thường (`False`); `POST.get("_field", "")` chứa mã trường trong `form` hoặc không có/không hợp lệ |
| `form` | tham số | Form / Mapping | hỗ trợ truy cập `form[field_code]` |
| `self.form_type` | trạng thái `self` | `str` | hướng gán review (vd `"reviewer"`, `"submission"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `is_htmx(self.request)` đúng và `field_code` tồn tại trong `form` | Trả về `render(self.request, "orga/review/assignment.html#assignment-field", {"form_field": form[field_code], "field_code": field_code, "direction": self.form_type})` |
| `is_htmx(self.request)` đúng và `field_code` không tồn tại trong `form` | Ném ngoại lệ `KeyError` |
| `is_htmx(self.request)` sai | Gọi và trả về `super().form_invalid(form)` |
