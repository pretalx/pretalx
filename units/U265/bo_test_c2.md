# U265 · `SubmissionsEditView.signup_enabled` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 499–504)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U265-WB-01 | `START → 1 → EXIT` | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Sai |
| P2 | U265-WB-02 | `START → 1 → EXIT` | self.request.event.get_feature_flag("attendee_sig… = Sai |
| P3 | U265-WB-03 | `START → 1 → EXIT` | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U265-WB-01 | P1 | flag=True; requires_signup=False; state=SubmissionStates.ACCEPTED | expected=False ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Sai | Pass |
| U265-WB-02 | P2 | flag=False; requires_signup=True; state=SubmissionStates.ACCEPTED | expected=False ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Sai | Pass |
| U265-WB-03 | P3 | flag=True; requires_signup=True; state=SubmissionStates.ACCEPTED | expected=True ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
