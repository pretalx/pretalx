# Kiểm thử Hộp đen hợp nhất — V2-069 (`V1SubmitterAccessCodeSerializer.update`)

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Validated_data["track"] & self.initial_data | P1: track khác None → tracks.set([track]); P2: track=None và 'track' ∈ initial_data → tracks.clear(); P3: không có 'track' trong validated_data và initial_data → giữ nguyên | — |
| Validated_data["submission_type"] & self.initial_data | P1: submission_type khác None → submission_types.set([st]); P2: submission_type=None và 'submission_type' ∈ initial_data → submission_types.clear(); P3: không có 'submission_type' trong validated_data và initial_data → giữ nguyên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-069-BB-01` | Phân hoạch | track: P1; submission_type: P1 | initial_data={'track': 1, 'submission_type': 2} | validated_data={'track': t1, 'submission_type': st1, 'code': 'ABC'} | tracks.set([t1]), submission_types.set([st1]), super().update nhận {'code': 'ABC'}, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-02` | Phân hoạch | track: P2 (clear); submission_type: P2 (clear) | initial_data={'track': None, 'submission_type': None} | validated_data={'track': None, 'submission_type': None} | tracks.clear(), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-03` | Phân hoạch | track: P3 (giữ nguyên); submission_type: P3 (giữ nguyên) | initial_data={'code': 'XYZ'} | validated_data={'code': 'XYZ'} | Không gọi set()/clear() trên tracks và submission_types, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-04` | Phân hoạch | track: P1 (set); submission_type: P2 (clear) | initial_data={'track': 1, 'submission_type': None} | validated_data={'track': t1, 'submission_type': None} | tracks.set([t1]), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
