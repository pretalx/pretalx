# V2-069 · `V1SubmitterAccessCodeSerializer.update` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 132–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `validated_data["track"] & self.initial_data`, `validated_data["submission_type"] & self.initial_data`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| validated_data["track"] & self.initial_data | P1: track khác None → tracks.set([track]); P2: track=None và 'track' ∈ initial_data → tracks.clear(); P3: không có 'track' trong validated_data và initial_data → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| validated_data["submission_type"] & self.initial_data | P1: submission_type khác None → submission_types.set([st]); P2: submission_type=None và 'submission_type' ∈ initial_data → submission_types.clear(); P3: không có 'submission_type' trong validated_data và initial_data → giữ nguyên | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-069-BB-01 | track: P1; submission_type: P1 | initial_data={'track': 1, 'submission_type': 2} | validated_data={'track': t1, 'submission_type': st1, 'code': 'ABC'} | tracks.set([t1]), submission_types.set([st1]), super().update nhận {'code': 'ABC'}, trả về instance | Đúng như kết quả mong đợi | Pass |
| V2-069-BB-02 | track: P2 (clear); submission_type: P2 (clear) | initial_data={'track': None, 'submission_type': None} | validated_data={'track': None, 'submission_type': None} | tracks.clear(), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | Pass |
| V2-069-BB-03 | track: P3 (giữ nguyên); submission_type: P3 (giữ nguyên) | initial_data={'code': 'XYZ'} | validated_data={'code': 'XYZ'} | Không gọi set()/clear() trên tracks và submission_types, trả về instance | Đúng như kết quả mong đợi | Pass |
| V2-069-BB-04 | track: P1 (set); submission_type: P2 (clear) | initial_data={'track': 1, 'submission_type': None} | validated_data={'track': t1, 'submission_type': None} | tracks.set([t1]), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | Pass |
