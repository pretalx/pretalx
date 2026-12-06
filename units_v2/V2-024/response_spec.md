# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-024` (`CfPEditorField.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `CfPEditorField.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-024 `CfPEditorField.post`
`orga/views/cfp.py:1301-1345` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | chứa `request.POST` (dữ liệu form) và `request.event.cfp` (`cfp.fields` dict có hoặc chưa có `self.field_key`) |
| `self.field_key` | `self` | str | đã có trong `cfp.fields` hoặc chưa có trong `cfp.fields` |
| `self.step_id`, `self.field_label` | `self` | str | định danh bước và nhãn trường |
| `CfPFieldConfigForm` (từ `request.POST`) | phụ thuộc | Form | `is_valid()` ∈ `{True, False}`; `form.fields` có hoặc không chứa các khóa tùy chọn `min_length`, `max_length`, `max`, `min_number`, `max_number` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `form.is_valid() == False` | Render `orga/cfp/editor.html#field-modal` với context chứa `step_id`, `field_key`, `field_label`, `form`; không lưu `cfp` |
| `form.is_valid() == True` và `self.field_key` chưa có trong `cfp.fields` | Khởi tạo `cfp.fields[self.field_key]` từ `default_fields().get(self.field_key, {}).copy()`, cập nhật `visibility` và các trường giới hạn có trong `form.fields`, gọi `cfp.save()`, cập nhật `self.flow.update_field_config(...)`, render `orga/cfp/editor.html#step-content-inner` kèm header `HX-Trigger: closeModal` |
| `form.is_valid() == True` và `self.field_key` đã có trong `cfp.fields` | Cập nhật trực tiếp `cfp.fields[self.field_key]`, lưu `cfp`, cập nhật `flow`, trả response kèm `HX-Trigger: closeModal` |
