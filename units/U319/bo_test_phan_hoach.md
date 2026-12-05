# U319 · `SpeakerViewSet.can_change_submissions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/speaker.py` (dòng 95–98)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U319_SpeakerViewSet_can_change_submissions.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| user.has_perm('submission.orga_update_submission', event) | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U319-BB-01 | event: P1; perm: P1 | User orga có quyền sửa submission | event=E | Trả về True | Đúng như kết quả mong đợi | Pass |
| U319-BB-02 | event: P1; perm: P2 | User reviewer/anonymous | event=E | Trả về False | Đúng như kết quả mong đợi | Pass |
| U319-BB-03 | event: P2 | Sinh tài liệu API | event=None | Trả về None (falsy) | Đúng như kết quả mong đợi | Pass |
