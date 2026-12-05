# Bộ kiểm thử Hộp đen hợp nhất — V2-131 (`V1SubmitterAccessCodeSerializer.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance.tracks (phần tử đầu tiên track)`, `instance.submission_types (phần tử đầu tiên submission_type)`, `self.context.get('request') & tham số expand`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance.tracks (phần tử đầu tiên track)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có track; P2: rỗng (None) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `instance.submission_types (phần tử đầu tiên submission_type)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có submission_type; P2: rỗng (None) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.context.get('request') & tham số expand` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: request là None; P2: request không expand trường nào; P3: request có expand=track; P4: request có expand=submission_type; P5: request có expand=track,submission_type | Không áp dụng | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-131-BB-01` | Phân hoạch | track: P2 (None); submission_type: P2 (None); request: P1 (None) | tracks rỗng, submission_types rỗng, context={} | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-02` | Phân hoạch | track: P1; submission_type: P1; request: P2 (không expand) | track.pk=10, submission_type.pk=20, request.query_params={} | serializer.to_representation(instance) | data['track'] == 10 và data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-03` | Phân hoạch | track: P1; submission_type: P1; request: P3 (expand=track) | track.pk=10, submission_type.pk=20, expand='track' | serializer.to_representation(instance) | data['track'] là dict serialize từ _track_serializer; data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-04` | Phân hoạch | track: P1; submission_type: P1; request: P4 (expand=submission_type) | track.pk=10, submission_type.pk=20, expand='submission_type' | serializer.to_representation(instance) | data['track'] == 10; data['submission_type'] là dict serialize từ _submission_type_serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-05` | Phân hoạch | track: P1; submission_type: P1; request: P5 (expand=track,submission_type) | track.pk=10, submission_type.pk=20, expand='track,submission_type' | serializer.to_representation(instance) | Cả data['track'] và data['submission_type'] đều được serialize đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-06` | Phân hoạch | track: P2 (None); submission_type: P2 (None); request: P5 (expand=track,submission_type) | tracks rỗng, submission_types rỗng, expand='track,submission_type' | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None (không gọi serializer con) | Đúng như kết quả mong đợi | **Pass** |
