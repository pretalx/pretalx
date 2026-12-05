# V2-213 · `ReviewSerializer.to_representation` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/review.py` (dòng 163–167)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_213_ReviewSerializer_to_representation.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._hide_reviewer_identity` | P1: `True` (ẩn danh tính người đánh giá); P2: `False` (giữ nguyên `"user"`) | — | không có biên số – chỉ phân hoạch (`bool`) |
| `instance` | P1: `super().to_representation(instance)` trả về dict có khóa `"user"`; P2: dict không có khóa `"user"` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-213-BB-01 | _hide_reviewer_identity: P1; instance: P1 | `super().to_representation` trả về `{"id": 1, "user": "alice", "score": 5}` | `serializer.to_representation(instance)` với `_hide_reviewer_identity=True` | Trả về `{"id": 1, "score": 5}` (đã loại bỏ `"user"`) | Đúng như kết quả mong đợi | Pass |
| V2-213-BB-02 | _hide_reviewer_identity: P1; instance: P2 | `super().to_representation` trả về `{"id": 1, "score": 5}` (không có `"user"`) | `serializer.to_representation(instance)` với `_hide_reviewer_identity=True` | Không lỗi `KeyError`, trả về `{"id": 1, "score": 5}` | Đúng như kết quả mong đợi | Pass |
| V2-213-BB-03 | _hide_reviewer_identity: P2; instance: P1 | `super().to_representation` trả về `{"id": 1, "user": "alice", "score": 5}` | `serializer.to_representation(instance)` với `_hide_reviewer_identity=False` | Trả về `{"id": 1, "user": "alice", "score": 5}` (giữ nguyên `"user"`) | Đúng như kết quả mong đợi | Pass |
