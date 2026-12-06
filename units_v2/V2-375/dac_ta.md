### V2-375 `Room.clean`
`schedule/models/room.py:122-125` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.hidden` | trạng thái `self` | bool | `True` (ẩn phòng); `False` (hiển thị phòng) |
| `self.pk` | trạng thái `self` | int \| None | có khóa chính (đã lưu DB); `None` (phòng mới chưa lưu) |
| `self.is_in_use` | thuộc tính trạng thái `self` | bool | `True` (đang được dùng trong lịch trình hiện tại/dự kiến); `False` (không sử dụng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.hidden` là `True`, `self.pk` truthy và `self.is_in_use` là `True` | Gọi `super().clean()` rồi ném `ValidationError({"hidden": ROOM_IN_USE_ERROR})` |
| Các trường hợp còn lại (`hidden=False`, hoặc `pk=None`, hoặc `is_in_use=False`) | Gọi `super().clean()` và trả về `None` (không lỗi) |
