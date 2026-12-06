# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-329` (`TrackView.delete_handler`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `TrackView.delete_handler` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-329 `TrackView.delete_handler`
`orga/views/cfp.py:731-743` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | thuộc tính `self` | `Track` | track không được dùng trong proposal nào (`can_delete_track` trả `True`); track đang được dùng (`can_delete_track` trả `False`) |
| `request` | tham số | `HttpRequest` | yêu cầu HTTP hợp lệ |
| `*args`, `**kwargs` | tham số | tuple, dict | tham số truyền tiếp cho `delete_view` hoặc `super().delete_handler` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `can_delete_track(self.object)` trả `False` | Gọi `messages.error(request, "This track is in use in a proposal and cannot be deleted.")` và trả về kết quả của `self.delete_view(request, *args, **kwargs)` |
| `can_delete_track(self.object)` trả `True` và `super().delete_handler` thành công | Trả về kết quả của `super().delete_handler(request, *args, **kwargs)` |
| `can_delete_track(self.object)` trả `True` nhưng `super().delete_handler` ném `ProtectedError` | Bắt `ProtectedError`, gọi `messages.error(request, "This track is in use in a proposal and cannot be deleted.")` và trả về kết quả của `self.delete_view(request, *args, **kwargs)` |
