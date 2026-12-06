# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-061` (`PermissionRequired.permission_action`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/mixins.py`

Dưới đây là đặc tả Input / Output của unit `PermissionRequired.permission_action` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-061 `PermissionRequired.permission_action`
`common/views/mixins.py:175-189` · thuộc tính (@property / @cached_property) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.kwargs` | thuộc tính `self` | dict \| None | `None` / `{}` (rỗng); dict không chứa `"pk"` và `"code"`; dict chứa `"pk"` hoặc `"code"` |
| `self.create_permission_required` | thuộc tính `self` | str \| None | `None` / chuỗi rỗng; tên quyền tạo mới (khác rỗng) |
| `self.write_permission_required` | thuộc tính `self` | str \| None | `None`; tên quyền ghi |
| `self._check_permission(perm)` | phương thức `self` | bool | `True` (có quyền); `False` (không có quyền) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.kwargs` có phần tử và không chứa `"pk"`, `"code"`, có `create_permission_required`, không có quyền tạo | Ném `Http404` |
| `self.kwargs` có phần tử và không chứa `"pk"`, `"code"`, có `create_permission_required`, có quyền tạo | Trả về `"create"` |
| `self.kwargs` có phần tử và không chứa `"pk"`, `"code"`, không có `create_permission_required`, có quyền ghi | Trả về `"create"` |
| `self.kwargs` có phần tử và không chứa `"pk"`, `"code"`, không có `create_permission_required`, không có quyền ghi | Trả về `"view"` |
| `self.kwargs` rỗng/`None` hoặc chứa `"pk"`/`"code"`, có quyền ghi | Trả về `"edit"` |
| `self.kwargs` rỗng/`None` hoặc chứa `"pk"`/`"code"`, không có quyền ghi | Trả về `"view"` |
