# U199 · `Submission.requires_signup` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 684–694)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U199_Submission_requires_signup.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _annotated_requires_signup | P1: True/False (ưu tiên); P2: None/không có | - | không có biên số – chỉ phân hoạch |
| attendee_signup_required | P1: True; P2: False; P3: None (kế thừa) | - | không có biên số – chỉ phân hoạch |
| track | P1: track yêu cầu signup; P2: không/không có track | - | không có biên số – chỉ phân hoạch |
| submission_type_id | P1: None (chưa có); P2: có, type yêu cầu; P3: có, không yêu cầu | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U199-BB-01 | _annotated_requires_signup: P1 | _annotated_requires_signup=False, attendee_signup_required=True | requires_signup | False | Đúng như kết quả mong đợi | Pass |
| U199-BB-02 | _annotated_requires_signup: P2; attendee_signup_required: P1 | attendee_signup_required=True | requires_signup | True | Đúng như kết quả mong đợi | Pass |
| U199-BB-03 | _annotated_requires_signup: P2; attendee_signup_required: P2; track: P1 | attendee_signup_required=False, track yêu cầu | requires_signup | False | Đúng như kết quả mong đợi | Pass |
| U199-BB-04 | _annotated_requires_signup: P2; attendee_signup_required: P3; track: P1; submission_type_id: P1 | attendee=None, track yêu cầu, không type | requires_signup | True | Đúng như kết quả mong đợi | Pass |
| U199-BB-05 | _annotated_requires_signup: P2; attendee_signup_required: P3; track: P2; submission_type_id: P2 | attendee=None, track không yêu cầu, type yêu cầu | requires_signup | True | Đúng như kết quả mong đợi | Pass |
| U199-BB-06 | _annotated_requires_signup: P2; attendee_signup_required: P3; track: P2; submission_type_id: P3 | attendee=None, không track, type không yêu cầu | requires_signup | False | Đúng như kết quả mong đợi | Pass |
