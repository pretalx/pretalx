# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-046` (`InfoStep.get_resource_formset`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/steps.py`

Dưới đây là đặc tả Input / Output của unit `InfoStep.get_resource_formset` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-046 `InfoStep.get_resource_formset`
`cfp/flow/steps.py:106-132` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission \| None` | đối tượng có `submission.resources.all()`; `None` (dùng `Resource.objects.none()`) |
| `from_storage` | tham số | `bool` | `False` (mặc định), `True` |
| `self._resources_enabled` | trạng thái `self` | `bool` | `False` (tắt tính năng resource), `True` (bật) |
| `self.request` | trạng thái `self` | `HttpRequest` | `method == "POST"` kèm `POST`, `FILES`; hoặc `method != "POST"` (vd `"GET"`) |
| `self._get_stored_resource_files()` | trạng thái `self` | `dict` | rỗng `{}`; có key chưa tồn tại trong `request.FILES`; có key trùng với `request.FILES` |
| `self.cfp_session` | trạng thái `self` | `dict` | có `data.info__resources` không rỗng; hoặc rỗng / thiếu key |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._resources_enabled` là `False` | Trả về `None` |
| `self._resources_enabled` là `True`, `request.method == "POST"` và `from_storage=False` | Trả về formset khởi tạo từ `request.POST`, `files` (gộp `request.FILES` với các file lưu tạm không bị ghi đè), `queryset`, `prefix="resource"` |
| `self._resources_enabled` là `True`, không thuộc nhánh POST (hoặc `from_storage=True`), và có dữ liệu `info__resources` trong `cfp_session` | Trả về formset khởi tạo từ `QueryDict` chứa `stored`, `files=self.get_files()`, `queryset`, `prefix="resource"` |
| Các trường hợp còn lại (`_resources_enabled=True`, không có dữ liệu POST/stored) | Trả về formset rỗng chỉ có `queryset` và `prefix="resource"` |
