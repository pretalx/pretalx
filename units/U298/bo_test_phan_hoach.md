# U298 · `set_verification_state` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 304–321)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U298_set_verification_state.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| state | P1: VERIFIED; P2: UNVERIFIED | P3: giá trị khác (vd PENDING) | không có biên số – chỉ phân hoạch |
| state hiện tại == state | P1: khác (đổi); P2: bằng (no-op) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U298-BB-01 | state: P1; state hiện tại == state: P1 | user UNVERIFIED | set_verification_state(user, VERIFIED, actor=admin) | user.email_verification_state==VERIFIED lưu DB (update_fields); log 'pretalx.user.email.verification.set' orga=True data {'state': VERIFIED} | Đúng như kết quả mong đợi | Pass |
| U298-BB-02 | state: P2; state hiện tại == state: P2 | user UNVERIFIED | set_verification_state(user, UNVERIFIED, actor=admin) | Trả None, không save, không log | Đúng như kết quả mong đợi | Pass |
| U298-BB-03 | state: P3 | - | state='pending' | ValueError 'Administrators may only set accounts to verified or unverified' | Đúng như kết quả mong đợi | Pass |
