# Kiểm thử Hộp đen hợp nhất — V2-069 (`V1SubmitterAccessCodeSerializer.update`)

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến trạng thái rời rạc (có/không có khóa và giá trị `None`/khác `None`), không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị chủ đề mới (validated_data["track"]) | P1: khác None → gán tracks.set([track]); P2: None hoặc không có khóa | — |
| Khóa 'track' trong dữ liệu gốc (self.initial_data) | P1: có khóa 'track' → xóa tracks.clear() khi giá trị None; P2: không có khóa 'track' → giữ nguyên | — |
| Giá trị loại bài nộp mới (validated_data["submission_type"]) | P1: khác None → gán submission_types.set([st]); P2: None hoặc không có khóa | — |
| Khóa 'submission_type' trong dữ liệu gốc (self.initial_data) | P1: có khóa 'submission_type' → xóa submission_types.clear() khi giá trị None; P2: không có khóa 'submission_type' → giữ nguyên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-069-BB-01` | Phân hoạch | validated_data['track']: P1; validated_data['submission_type']: P1 | initial_data={'track': 1, 'submission_type': 2} | validated_data={'track': t1, 'submission_type': st1, 'code': 'ABC'} | tracks.set([t1]), submission_types.set([st1]), super().update nhận {'code': 'ABC'}, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-02` | Phân hoạch | validated_data['track']: P2; initial_data['track']: P1; validated_data['submission_type']: P2; initial_data['submission_type']: P1 | initial_data={'track': None, 'submission_type': None} | validated_data={'track': None, 'submission_type': None} | tracks.clear(), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-03` | Phân hoạch | validated_data['track']: P2; initial_data['track']: P2; validated_data['submission_type']: P2; initial_data['submission_type']: P2 | initial_data={'code': 'XYZ'} | validated_data={'code': 'XYZ'} | Không gọi set()/clear() trên tracks và submission_types, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-04` | Phân hoạch | validated_data['track']: P1; validated_data['submission_type']: P2; initial_data['submission_type']: P1 | initial_data={'track': 1, 'submission_type': None} | validated_data={'track': t1, 'submission_type': None} | tracks.set([t1]), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
