# U381 · `UserForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 281–303)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U381_UserForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| orga | P1: True (giữ keep_logged_in); P2: False (xóa) | - | không có biên số – chỉ phân hoạch |
| kwargs 'event' | P1: có (bị bỏ); P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U381-BB-01 | orga: P1; kwargs 'event': P1 | - | UserForm(request=req, orga=True, hide_register=True, event=ev, success_url='/x') | Không ném TypeError (event bị pop); fields có 'keep_logged_in'; hide_register True; success_url=='/x' | Đúng như kết quả mong đợi | Pass |
| U381-BB-02 | orga: P2; kwargs 'event': P2 | - | UserForm(request=req) | 'keep_logged_in' không có trong fields; is_registration False; self.request == req | Đúng như kết quả mong đợi | Pass |
