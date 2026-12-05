# Kiểm thử Hộp đen hợp nhất — V2-131 (`V1SubmitterAccessCodeSerializer.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance.tracks (phần tử đầu tiên track) | P1: có track; P2: rỗng (None) | Không áp dụng |
| Instance.loại bài nộp (phần tử đầu tiên submission_type) | P1: có submission_type; P2: rỗng (None) | Không áp dụng |
| Self.context.get('request') & tham số expand | P1: request là None; P2: request không expand trường nào; P3: request có expand=track; P4: request có expand=submission_type; P5: request có expand=track,submission_type | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-131-BB-01` | Phân hoạch | track: P2 (None); submission_type: P2 (None); request: P1 (None) | tracks rỗng, submission_types rỗng, context={} | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-02` | Phân hoạch | track: P1; submission_type: P1; request: P2 (không expand) | track.pk=10, submission_type.pk=20, request.query_params={} | serializer.to_representation(instance) | data['track'] == 10 và data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-03` | Phân hoạch | track: P1; submission_type: P1; request: P3 (expand=track) | track.pk=10, submission_type.pk=20, expand='track' | serializer.to_representation(instance) | data['track'] là dict serialize từ _track_serializer; data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-04` | Phân hoạch | track: P1; submission_type: P1; request: P4 (expand=submission_type) | track.pk=10, submission_type.pk=20, expand='submission_type' | serializer.to_representation(instance) | data['track'] == 10; data['submission_type'] là dict serialize từ _submission_type_serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-05` | Phân hoạch | track: P1; submission_type: P1; request: P5 (expand=track,submission_type) | track.pk=10, submission_type.pk=20, expand='track,submission_type' | serializer.to_representation(instance) | Cả data['track'] và data['submission_type'] đều được serialize đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-06` | Phân hoạch | track: P2 (None); submission_type: P2 (None); request: P5 (expand=track,submission_type) | tracks rỗng, submission_types rỗng, expand='track,submission_type' | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None (không gọi serializer con) | Đúng như kết quả mong đợi | **Pass** |
