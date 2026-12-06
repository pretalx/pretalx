# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-103` (`InfoStep.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/steps.py`

Dưới đây là đặc tả Input / Output của unit `InfoStep.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-103 `InfoStep.get_context_data`
`cfp/flow/steps.py:201-216` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `**kwargs` | tham số | dict | tham số truyền tiếp cho `super().get_context_data(**kwargs)` |
| `self.resource_formset` | thuộc tính `self` | FormSet \| None | `None` (falsy) hoặc đối tượng formset có thuộc tính `.forms` (0, 1 hoặc nhiều form) |
| `self._get_stored_resource_files()` | phương thức `self` | dict | ánh xạ `{f"{form.prefix}-resource": file_obj}` (có hoặc không có khóa khớp) |
| `self._resources_enabled` | thuộc tính `self` | bool | `False`, `True` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `resource_formset` là `None`/falsy, `_resources_enabled=False` | Trả về `result` từ lớp cha, bổ sung `resource_formset=None`, `resources_enabled=False` (không có khóa `force_multipart`) |
| `resource_formset` truthy | Duyệt từng `form` trong `formset.forms`, gán `form.fields["resource"].widget.stored_filename = stored.name` nếu tìm thấy `f"{form.prefix}-resource"` trong `stored_files`, ngược lại gán `None` |
| `_resources_enabled=True` | Bổ sung thêm `result["force_multipart"] = True` |
