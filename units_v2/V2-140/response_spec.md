# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-140` (`InfoStep.is_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/steps.py`

Dưới đây là đặc tả Input / Output của unit `InfoStep.is_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-140 `InfoStep.is_valid`
`cfp/flow/steps.py:163-185` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().is_valid()` | lớp cha | `bool` | `True` (form chính hợp lệ) / `False` (form chính không hợp lệ) |
| `self._resources_enabled` | thuộc tính `self` | `bool` | `False` (tắt tài nguyên) / `True` (bật tài nguyên) |
| `self.resource_formset` | thuộc tính `self` | FormSet | `is_valid()` trả về `True` / `False`; có `non_form_errors()` |
| `self.request.POST` | thuộc tính `self` | `dict` / `QueryDict` | rỗng; có khóa bắt đầu bằng `"resource-"` và/hoặc khóa khác |
| `self.set_formset_files(formset)` | phương thức `self` | callable | thành công hoặc ném `ValidationError` |
| `self._resources_required` | thuộc tính `self` | `bool` | `True` (bắt buộc ≥1 tài nguyên) / `False` |
| `self._formset_has_resources(formset)` | phương thức `self` | `bool` | `True` (có tài nguyên) / `False` (không có tài nguyên) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_resources_enabled = False` | Trả về ngay `form_valid` (không đọc `resource_formset`, không ghi `cfp_session["data"]["info__resources"]`) |
| `_resources_enabled = True` | Lưu các cặp `(key, value)` có `key.startswith("resource-")` vào `self.cfp_session["data"]["info__resources"]` |
| `set_formset_files(formset)` ném `ValidationError` | Đặt `formset_valid = False` (không ném ngoại lệ ra ngoài) |
| `formset_valid` và `_resources_required` đều `True` nhưng `_formset_has_resources(formset)` là `False` | Thêm `"Please add at least one resource."` vào `formset.non_form_errors()` và đặt `formset_valid = False` |
| Kết quả trả về cuối cùng (khi `_resources_enabled = True`) | `form_valid and formset_valid` |
