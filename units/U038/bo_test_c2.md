# U038 · `Submission.editable` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 353–393)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U038_Submission_editable.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U038-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L365→L371 (Đúng); L376→L378 (Sai); L378→L383 (Sai) |
| P2 | U038-WB-02 | `START → 1 → 8 → 10 → 12 → EXIT` | L365→L385 (Sai); L385→L388 (Sai); L388→L393 (Sai) |
| P3 | U038-WB-03 | `START → 1 → 3 → 4 → EXIT` | L365→L371 (Đúng); L376→L377 (Đúng) |
| P4 | U038-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L365→L371 (Đúng); L376→L378 (Sai); L378→L379 (Đúng) |
| P5 | U038-WB-05 | `START → 1 → 8 → 9 → EXIT` | L365→L385 (Sai); L385→L386 (Đúng) |
| P6 | U038-WB-06 | `START → 1 → 8 → 10 → 11 → EXIT` | L365→L385 (Sai); L385→L388 (Sai); L388→L389 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U038-WB-01 | P1 | deadline_delta=datetime.timedelta(days=1); access_code=None; track_requires_code=False; type_requires_code=False | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L378 (Sai); L378→L383 (Sai) | Pass |
| U038-WB-02 | P2 | state=SubmissionStates.ACCEPTED; speakers_can_edit=True; deadline_delta=datetime.timedelta(days=-1); active_review_phase=None | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L388 (Sai); L388→L393 (Sai) | Pass |
| U038-WB-03 | P3 | deadline_delta=datetime.timedelta(days=1); access_code=namespace(time_valid=False); track_requires_code=True; type_requires_code=False | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L377 (Đúng) | Pass |
| U038-WB-04 | P4 | deadline_delta=datetime.timedelta(days=1); access_code=None; track_requires_code=False; type_requires_code=True | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L378 (Sai); L378→L379 (Đúng) | Pass |
| U038-WB-05 | P5 | state=SubmissionStates.SUBMITTED; speakers_can_edit=False; deadline_delta=datetime.timedelta(days=1); active_review_phase=None | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L386 (Đúng) | Pass |
| U038-WB-06 | P6 | state=SubmissionStates.SUBMITTED; speakers_can_edit=True; deadline_delta=datetime.timedelta(days=1); active_review_phase=None | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L388 (Sai); L388→L389 (Đúng) | Pass |
