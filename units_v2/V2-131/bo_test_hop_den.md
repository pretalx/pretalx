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
| Chủ đề đầu tiên của mã (instance.tracks) | P1: có chủ đề; P2: rỗng (None) | Không áp dụng |
| Loại bài nộp đầu tiên của mã (instance.submission_types) | P1: có loại bài nộp; P2: rỗng (None) | Không áp dụng |
| Yêu cầu HTTP trong ngữ cảnh (context["request"]) | P1: có đối tượng request; P2: không có (None) | Không áp dụng |
| Tham số mở rộng (expand) | P1: không mở rộng trường nào; P2: expand=track; P3: expand=submission_type; P4: expand=track và submission_type | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-131-BB-01` | Phân hoạch | tracks: P2; submission_types: P2; request: P2 (None) | tracks rỗng, submission_types rỗng, context={} | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-02` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P1 | track.pk=10, submission_type.pk=20, request.query_params={} | serializer.to_representation(instance) | data['track'] == 10 và data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-03` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P2 (track) | track.pk=10, submission_type.pk=20, expand='track' | serializer.to_representation(instance) | data['track'] là dict serialize từ _track_serializer; data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-04` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P3 (submission_type) | track.pk=10, submission_type.pk=20, expand='submission_type' | serializer.to_representation(instance) | data['track'] == 10; data['submission_type'] là dict serialize từ _submission_type_serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-05` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P4 (cả hai) | track.pk=10, submission_type.pk=20, expand='track,submission_type' | serializer.to_representation(instance) | Cả data['track'] và data['submission_type'] đều được serialize đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-06` | Phân hoạch | tracks: P2; submission_types: P2; request: P1; expand: P4 (cả hai) | tracks rỗng, submission_types rỗng, expand='track,submission_type' | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None (không gọi serializer con) | Đúng như kết quả mong đợi | **Pass** |
