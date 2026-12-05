# V2-222 · `SubmissionTypeViewSet.perform_destroy` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/submission.py` (dòng 569–579)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` (trạng thái cho phép xoá & ràng buộc DB) | P1: `can_delete_submission_type(instance) == True` và `super().perform_destroy` thành công → xoá thành công | P2: `can_delete_submission_type(instance) == False` → `ValidationError`; P3: `can_delete_submission_type(instance) == True` nhưng `super().perform_destroy` ném `ProtectedError` → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-222-BB-01 | `instance`: P1 | `can_delete_submission_type` trả về `True`; `super().perform_destroy` không lỗi | `perform_destroy(instance)` | Gọi `super().perform_destroy(instance)`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-222-BB-02 | `instance`: P2 | `can_delete_submission_type` trả về `False` | `perform_destroy(instance)` | Ném `ValidationError("This session type is in use in a proposal and cannot be deleted.")`, không gọi `super().perform_destroy` | Đúng như kết quả mong đợi | Pass |
| V2-222-BB-03 | `instance`: P3 | `can_delete_submission_type` trả về `True`; `super().perform_destroy` ném `ProtectedError` | `perform_destroy(instance)` | Ném `ValidationError("This session type is in use in a proposal and cannot be deleted.")` | Đúng như kết quả mong đợi | Pass |
