# V2-231 · `SubmissionsEditView.signup_capacity` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 515–518)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_231_SubmissionsEditView_signup_capacity.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.signup_enabled` | P1: `False` → trả về `None`; P2: `True` → trả về `self.object.effective_signup_capacity` | không có | không có biên số – kiểu bool, chỉ phân hoạch |
| `self.object.effective_signup_capacity` | P1: số nguyên dương (vd. `50`); P2: `None` (không giới hạn chỗ) | không có | không có biên – hàm chỉ trả thẳng thuộc tính |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-231-BB-01 | `self.signup_enabled`: P1 | `view.signup_enabled = False`, `view.object.effective_signup_capacity = 50` | `view.signup_capacity` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-231-BB-02 | `self.signup_enabled`: P2; `effective_signup_capacity`: P1 | `view.signup_enabled = True`, `view.object.effective_signup_capacity = 50` | `view.signup_capacity` | Trả về `50` | Đúng như kết quả mong đợi | Pass |
| V2-231-BB-03 | `self.signup_enabled`: P2; `effective_signup_capacity`: P2 | `view.signup_enabled = True`, `view.object.effective_signup_capacity = None` | `view.signup_capacity` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
