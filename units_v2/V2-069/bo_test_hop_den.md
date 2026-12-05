# Bộ kiểm thử Hộp đen hợp nhất — V2-069 (`V1SubmitterAccessCodeSerializer.update`)

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `validated_data["track"] & self.initial_data`, `validated_data["submission_type"] & self.initial_data`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `validated_data["track"] & self.initial_data` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: track khác None → tracks.set([track]); P2: track=None và 'track' ∈ initial_data → tracks.clear(); P3: không có 'track' trong validated_data và initial_data → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| `validated_data["submission_type"] & self.initial_data` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: submission_type khác None → submission_types.set([st]); P2: submission_type=None và 'submission_type' ∈ initial_data → submission_types.clear(); P3: không có 'submission_type' trong validated_data và initial_data → giữ nguyên | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-069-BB-01` | Phân hoạch | track: P1; submission_type: P1 | initial_data={'track': 1, 'submission_type': 2} | validated_data={'track': t1, 'submission_type': st1, 'code': 'ABC'} | tracks.set([t1]), submission_types.set([st1]), super().update nhận {'code': 'ABC'}, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-02` | Phân hoạch | track: P2 (clear); submission_type: P2 (clear) | initial_data={'track': None, 'submission_type': None} | validated_data={'track': None, 'submission_type': None} | tracks.clear(), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-03` | Phân hoạch | track: P3 (giữ nguyên); submission_type: P3 (giữ nguyên) | initial_data={'code': 'XYZ'} | validated_data={'code': 'XYZ'} | Không gọi set()/clear() trên tracks và submission_types, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-04` | Phân hoạch | track: P1 (set); submission_type: P2 (clear) | initial_data={'track': 1, 'submission_type': None} | validated_data={'track': t1, 'submission_type': None} | tracks.set([t1]), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
