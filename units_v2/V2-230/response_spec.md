# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-230` (`SubmissionsEditView.formset`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/user.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionsEditView.formset` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-230 `SubmissionsEditView.formset`
`cfp/views/user.py:439-460` · thuộc tính (`@context`, `@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._resources_enabled` | thuộc tính `self` | bool | `True` (bật tài nguyên) hoặc `False` (tắt tài nguyên) |
| `self.request.method` | thuộc tính `self` | str | `"POST"` (truyền `request.POST` và `request.FILES`) hoặc phương thức khác như `"GET"` (truyền `None`, `files=None`) |
| `self.object` | thuộc tính `self` | Submission \| None | đối tượng submission có `.resources.select_related(...)` hoặc `None` (dùng `Resource.objects.none()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._resources_enabled` là `False` | Trả về `None`, không gọi `inlineformset_factory` |
| `self._resources_enabled` là `True` | Tạo `formset_class = inlineformset_factory(Submission, Resource, form=ResourceForm, formset=BaseModelFormSet, can_delete=True, extra=0)` và trả về instance với `data`/`files` theo `request.method`, `queryset` theo `self.object`, `prefix="resource"` |
