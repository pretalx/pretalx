# V2-069 · `V1SubmitterAccessCodeSerializer.update` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 132–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`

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
