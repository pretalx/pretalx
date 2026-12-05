# Kiểm thử Hộp đen hợp nhất — V2-214 (`RoomOrgaSerializer.update`)

- **File nguồn:** `src/pretalx/api/serializers/room.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_214_RoomOrgaSerializer_update.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Validated_data | P1: không có khóa "availabilities" hoặc "availabilities": None; P2: có "availabilities" là danh sách có phần tử; P3: có "availabilities": [] (rỗng nhưng khác None) | — |
| Instance | P1: đối tượng Room hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-214-BB-01` | Phân hoạch | validated_data: P1; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall"}) | Gọi super().update(room_obj, {"name": "Main Hall"}), không gọi replace_from_serializer_data, trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-02` | Phân hoạch | validated_data: P2; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall", "availabilities": [{"start": "09:00"}]}) | Tách "availabilities", gọi super().update(room_obj, {"name": "Main Hall"}), gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[{"start": "09:00"}]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-03` | Phân hoạch | validated_data: P3; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"availabilities": []}) | Gọi super().update(room_obj, {}) và vẫn gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
