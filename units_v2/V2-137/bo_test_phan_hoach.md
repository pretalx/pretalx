# V2-137 · `SubmissionViewSet.get_unversioned_serializer_class` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/submission.py` (dòng 222–227)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_137_SubmissionViewSet_get_unversioned_serializer_class.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.can_change_submissions` | P1: `True`; P2: `False` | Không áp dụng | không có biên số (`bool`) – chỉ phân hoạch |
| `self.is_orga` | P1: `True`; P2: `False` | Không áp dụng | không có biên số (`bool`) – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-137-BB-01 | `can_change_submissions`: P1 (`True`); `is_orga`: P1 (`True`) | `self = SimpleNamespace(can_change_submissions=True, is_orga=True)` | `SubmissionViewSet.get_unversioned_serializer_class(self)` | `SubmissionOrgaSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-137-BB-02 | `can_change_submissions`: P1 (`True`); `is_orga`: P2 (`False`) | `self = SimpleNamespace(can_change_submissions=True, is_orga=False)` | `SubmissionViewSet.get_unversioned_serializer_class(self)` | `SubmissionOrgaSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-137-BB-03 | `can_change_submissions`: P2 (`False`); `is_orga`: P1 (`True`) | `self = SimpleNamespace(can_change_submissions=False, is_orga=True)` | `SubmissionViewSet.get_unversioned_serializer_class(self)` | `SubmissionReviewerSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-137-BB-04 | `can_change_submissions`: P2 (`False`); `is_orga`: P2 (`False`) | `self = SimpleNamespace(can_change_submissions=False, is_orga=False)` | `SubmissionViewSet.get_unversioned_serializer_class(self)` | `SubmissionSerializer` | Đúng như kết quả mong đợi | Pass |
