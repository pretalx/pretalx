# U199 · `Submission.requires_signup` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 684–694)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U199_Submission_requires_signup.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U199-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L686→L688 (Sai); L688→L690 (Sai); L691→L694 (Sai) |
| P2 | U199-WB-02 | `START → 1 → 3 → 4 → EXIT` | L686→L688 (Sai); L688→L689 (Đúng) |
| P3 | U199-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L686→L688 (Sai); L688→L690 (Sai); L691→L693 (Đúng) |
| P4 | U199-WB-04 | `START → 1 → 2 → EXIT` | L686→L687 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U199-WB-01 | P1 | annotated=None; attendee_signup_required=None; track_id=1; track_requires=False; submission_type_id=2; type_requires=False | expected=False ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L690 (Sai); L691→L694 (Sai) | Pass |
| U199-WB-02 | P2 | annotated=None; attendee_signup_required=False; track_id=1; track_requires=True; submission_type_id=1; type_requires=True | expected=False ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L689 (Đúng) | Pass |
| U199-WB-03 | P3 | annotated=None; attendee_signup_required=None; track_id=1; track_requires=True; submission_type_id=None; type_requires=False | expected=True ¦ assert Submission.requires_signup.func(sub) is expected | L686→L688 (Sai); L688→L690 (Sai); L691→L693 (Đúng) | Pass |
| U199-WB-04 | P4 | annotated=True; attendee_signup_required=False; track_id=None; track_requires=False; submission_type_id=None; type_requires=False | expected=True ¦ assert Submission.requires_signup.func(sub) is expected | L686→L687 (Đúng) | Pass |
