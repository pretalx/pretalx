# V2-214 · `RoomOrgaSerializer.update` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/room.py` (dòng 51–58)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_214_RoomOrgaSerializer_update.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `validated_data` | P1: không có khóa `"availabilities"` hoặc `"availabilities": None`; P2: có `"availabilities"` là danh sách có phần tử; P3: có `"availabilities": []` (rỗng nhưng khác `None`) | — | không có biên số – chỉ phân hoạch |
| `instance` | P1: đối tượng `Room` hợp lệ | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-214-BB-01 | validated_data: P1; instance: P1 | Stub `super().update` và `replace_from_serializer_data` | `serializer.update(room_obj, {"name": "Main Hall"})` | Gọi `super().update(room_obj, {"name": "Main Hall"})`, không gọi `replace_from_serializer_data`, trả về `updated_room` | Đúng như kết quả mong đợi | Pass |
| V2-214-BB-02 | validated_data: P2; instance: P1 | Stub `super().update` và `replace_from_serializer_data` | `serializer.update(room_obj, {"name": "Main Hall", "availabilities": [{"start": "09:00"}]})` | Tách `"availabilities"`, gọi `super().update(room_obj, {"name": "Main Hall"})`, gọi `replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[{"start": "09:00"}])`, trả về `updated_room` | Đúng như kết quả mong đợi | Pass |
| V2-214-BB-03 | validated_data: P3; instance: P1 | Stub `super().update` và `replace_from_serializer_data` | `serializer.update(room_obj, {"availabilities": []})` | Gọi `super().update(room_obj, {})` và vẫn gọi `replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[])`, trả về `updated_room` | Đúng như kết quả mong đợi | Pass |
