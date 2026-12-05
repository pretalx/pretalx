# U317 · `AnswerOptionViewSet.get_unversioned_serializer_class` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/question.py` (dòng 196–199)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U317_AnswerOptionViewSet_get_unversioned_serializer_class.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.action | P1: 'create'; P2: khác ('list','retrieve','update', None) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U317-BB-01 | action: P1 | ViewSet action='create' | gọi get_unversioned_serializer_class() | Trả về AnswerOptionCreateSerializer | Đúng như kết quả mong đợi | Pass |
| U317-BB-02 | action: P2 | action='list' | gọi get_unversioned_serializer_class() | Trả về self.serializer_class | Đúng như kết quả mong đợi | Pass |
