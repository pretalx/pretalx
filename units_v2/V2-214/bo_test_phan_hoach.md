# V2-214 · `RoomOrgaSerializer.update` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/room.py` (dòng 51–58)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_214_RoomOrgaSerializer_update.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``validated_data``, ``instance``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
