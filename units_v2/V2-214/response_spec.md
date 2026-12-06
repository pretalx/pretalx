# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-214` (`RoomOrgaSerializer.update`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/room.py`

Dưới đây là đặc tả Input / Output của unit `RoomOrgaSerializer.update` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-214 `RoomOrgaSerializer.update`
`api/serializers/room.py:51-58` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `Room` (object) | đối tượng phòng cần cập nhật |
| `validated_data` | tham số | `dict` | không có khóa `"availabilities"` hoặc `"availabilities": None`; có `"availabilities"` khác `None` (list rỗng hoặc có phần tử) |
| `self.event` | self | `Event` (object) | sự kiện gắn với serializer |

**Output**: `Room` (giá trị `room` trả về từ `super().update(instance, validated_data)`)

| Điều kiện | Kết quả |
|---|---|
| `validated_data.pop("availabilities", None)` khác `None` | Tách `"availabilities"`, gọi `super().update(instance, validated_data)`, sau đó gọi `replace_from_serializer_data(event=self.event, instance=room, availabilities_data=availabilities_data)` và trả về `room` |
| `validated_data.pop("availabilities", None)` là `None` | Gọi `super().update(instance, validated_data)`, không gọi `replace_from_serializer_data`, trả về `room` |
