# Bộ kiểm thử Hộp đen hợp nhất — V2-214 (`RoomOrgaSerializer.update`)

- **File nguồn:** `src/pretalx/api/serializers/room.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_214_RoomOrgaSerializer_update.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `validated_data`, `instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `validated_data` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: không có khóa "availabilities" hoặc "availabilities": None; P2: có "availabilities" là danh sách có phần tử; P3: có "availabilities": [] (rỗng nhưng khác None) | — | không có biên số – chỉ phân hoạch |
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng Room hợp lệ | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-214-BB-01` | Phân hoạch | validated_data: P1; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall"}) | Gọi super().update(room_obj, {"name": "Main Hall"}), không gọi replace_from_serializer_data, trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-02` | Phân hoạch | validated_data: P2; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"name": "Main Hall", "availabilities": [{"start": "09:00"}]}) | Tách "availabilities", gọi super().update(room_obj, {"name": "Main Hall"}), gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[{"start": "09:00"}]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
| `V2-214-BB-03` | Phân hoạch | validated_data: P3; instance: P1 | Stub super().update và replace_from_serializer_data | serializer.update(room_obj, {"availabilities": []}) | Gọi super().update(room_obj, {}) và vẫn gọi replace_from_serializer_data(event=event, instance=updated_room, availabilities_data=[]), trả về updated_room | Đúng như kết quả mong đợi | **Pass** |
