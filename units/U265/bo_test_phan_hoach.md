# U265 · `SubmissionsEditView.signup_enabled` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 499–504)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U265_SubmissionsEditView_signup_enabled.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| feature flag attendee_signup | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| object.requires_signup | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| object.state | P1: accepted/confirmed | P2: submitted/rejected/... | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U265-BB-01 | feature flag attendee_signup: P1; object.requires_signup: P1; object.state: P1 | flag attendee_signup True, requires_signup True, state 'confirmed' | signup_enabled | Trả về True | Đúng như kết quả mong đợi | Pass |
| U265-BB-02 | feature flag attendee_signup: P2; object.requires_signup: P1; object.state: P1 | flag False, requires_signup True, state 'confirmed' | signup_enabled | Trả về False | Đúng như kết quả mong đợi | Pass |
| U265-BB-03 | feature flag attendee_signup: P1; object.requires_signup: P2; object.state: P1 | flag True, requires_signup False, state 'accepted' | signup_enabled | Trả về False | Đúng như kết quả mong đợi | Pass |
| U265-BB-04 | feature flag attendee_signup: P1; object.requires_signup: P1; object.state: P2 | flag True, requires_signup True, state 'submitted' | signup_enabled | Trả về False | Đúng như kết quả mong đợi | Pass |
