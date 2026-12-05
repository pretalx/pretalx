# U293 · `ReviewAssignment.form_type` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 823–827)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U293_ReviewAssignment_form_type.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.GET['direction'] | D1: 'reviewer'; D2: 'submission' | D3: thiếu/None; D4: ''; D5: giá trị khác (vd 'foo', 'Submission') | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U293-BB-01 | GET['direction']: D1 | user orga có quyền event.update_event, GET /orga/event/<e>/reviews/assign/ | ?direction=reviewer | 'reviewer' | Đúng như kết quả mong đợi | Pass |
| U293-BB-02 | GET['direction']: D2 | user orga có quyền event.update_event, GET /orga/event/<e>/reviews/assign/ | ?direction=submission | 'submission' | Đúng như kết quả mong đợi | Pass |
| U293-BB-03 | GET['direction']: D3 | user orga có quyền event.update_event, GET /orga/event/<e>/reviews/assign/ | không có tham số direction | 'reviewer' | Đúng như kết quả mong đợi | Pass |
| U293-BB-04 | GET['direction']: D4 | user orga có quyền event.update_event, GET /orga/event/<e>/reviews/assign/ | ?direction= | 'reviewer' | Đúng như kết quả mong đợi | Pass |
| U293-BB-05 | GET['direction']: D5 | user orga có quyền event.update_event, GET /orga/event/<e>/reviews/assign/ | ?direction=foo | 'reviewer' | Đúng như kết quả mong đợi | Pass |
