# U239 · `GenericVerifyView.render_result` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/verification.py` (dòng 131–138)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U239_GenericVerifyView_render_result.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user | P1: đối tượng User; P2: None | - | không có biên số – chỉ phân hoạch |
| error | P1: None; P2: 'expired'/'invalid'/'pending_expired'/'already_verified' | - | không có biên số – chỉ phân hoạch |
| kind | P1: KIND_CHANGE ('change'); P2: KIND_VERIFY ('verify'); P3: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U239-BB-01 | user: P1; error: P1; kind: P1 | User email='a@x.org', pending_email='b@x.org'; template_name đặt sẵn | render_result(user, 'change', None) | TemplateResponse 200; context target_email='b@x.org', kind='change', error=None | Đúng như kết quả mong đợi | Pass |
| U239-BB-02 | user: P1; error: P1; kind: P2 | User email='a@x.org', pending_email='b@x.org' | render_result(user, 'verify', None) | context target_email='a@x.org', kind='verify' | Đúng như kết quả mong đợi | Pass |
| U239-BB-03 | user: P2; error: P2; kind: P3 | - | render_result(None, None, 'invalid') | context target_email=None, error='invalid', kind=None; status 200 | Đúng như kết quả mong đợi | Pass |
