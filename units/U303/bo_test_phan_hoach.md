# U303 · `TalkSlot.signup_status` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 201–206)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U303_TalkSlot_signup_status.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _annotated_signup_status | P1: có thuộc tính (kể cả None); P2: không có |  | không có biên số – chỉ phân hoạch |
| submission_id | P1: có; P2: None |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U303-BB-01 | annotated: P1; submission: P2 | Slot break (submission_id=None), slot._annotated_signup_status='full' | slot.signup_status | 'full' (không truy cập submission) | Đúng như kết quả mong đợi | Pass |
| U303-BB-02 | annotated: P2; submission: P1 | Không annotate; submission.signup_status='open' | slot.signup_status | 'open' | Đúng như kết quả mong đợi | Pass |
