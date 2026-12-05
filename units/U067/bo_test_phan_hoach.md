# U067 · `SubmissionOrgaForm._configure_attendee_signup_required` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 419–454)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U067_SubmissionOrgaForm__configure_attendee_signup_required.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| feature flag attendee_signup | P1: bật; P2: tắt (pop field) | - | không có biên số – chỉ phân hoạch |
| Input [self] → field attendee_signup_required trong form | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| Input [self] → track/type attendee_signup_required (inherited) | P1: một trong hai True; P2: cả hai False/không có | - | không có biên số – chỉ phân hoạch |
| instance._state.adding & instance.attendee_signup_required | P1: đã lưu, True; P2: đã lưu, False; P3: đã lưu, None; P4: adding | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U067-BB-01 | attendee_signup: P1; field: P1; inherited: P1; instance: P1 | flag bật; instance đã lưu, track T(attendee_signup_required=True), attendee_signup_required=True | khởi tạo form | choices[0]=('unknown','Default (currently: Requires signup)'); initial['attendee_signup_required']='true' | Đúng như kết quả mong đợi | Pass |
| U067-BB-02 | attendee_signup: P1; field: P1; inherited: P2; instance: P2 | flag bật; instance đã lưu, track False, type False, attendee_signup_required=False | khởi tạo form | choices[0]=('unknown','Default (currently: No signup)'); choices có 'true','false'; initial='false' | Đúng như kết quả mong đợi | Pass |
| U067-BB-03 | attendee_signup: P1; field: P1; inherited: P2; instance: P3 | flag bật; instance đã lưu, track/type không yêu cầu, attendee_signup_required=None | khởi tạo form | initial='unknown'; label default 'No signup' | Đúng như kết quả mong đợi | Pass |
| U067-BB-04 | attendee_signup: P1; field: P1; inherited: P1; instance: P4 | instance mới, type ST(attendee_signup_required=True) | khởi tạo form | initial='unknown'; label default 'Requires signup' | Đúng như kết quả mong đợi | Pass |
| U067-BB-05 | attendee_signup: P2 | flag tắt | khởi tạo form | 'attendee_signup_required' không có trong fields | Đúng như kết quả mong đợi | Pass |
| U067-BB-06 | attendee_signup: P1; field: P2 | flag bật, field đã bị loại khỏi Meta | khởi tạo form | Return sớm; không lỗi | Đúng như kết quả mong đợi | Pass |
