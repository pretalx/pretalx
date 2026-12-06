# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-164` (`CRUDView.dispatch`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.dispatch` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-164 `CRUDView.dispatch`
`common/views/generic.py:353-358` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.is_generic` | thuộc tính `self` | `bool` | `False` (hành động trên đối tượng cụ thể, cần tải `self.object = self.get_object()`); `True` (hành động tổng quát như `list`/`create`, không gọi `get_object()`) |
| `self.has_permission(self.get_permission_required())` | trạng thái/phương thức `self` | `bool` | `False` (không có quyền → gọi `self.permission_denied()`); `True` (có quyền → gọi `super().dispatch(request, *args, **kwargs)`) |
| `request`, `*args`, `**kwargs` | tham số | `HttpRequest`, `Any` | chuyển tiếp cho `super().dispatch(request, *args, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.is_generic` là `False` | Gọi `self.get_object()` và gán vào `self.object` trước khi kiểm tra quyền |
| `self.is_generic` là `True` | Không gọi `self.get_object()` |
| `self.has_permission(self.get_permission_required())` là `False` | Trả về `self.permission_denied()`, không gọi `super().dispatch` |
| `self.has_permission(self.get_permission_required())` là `True` | Trả về `super().dispatch(request, *args, **kwargs)` |
