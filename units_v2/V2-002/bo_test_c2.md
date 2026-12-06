# V2-002 · `SubmissionOrgaForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_002_SubmissionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 37`, `E = 53`, `V(G) = 18`, `C2 = 34/34 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-002-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 6 → 9 → 10 → 11 → 12 → 13 → 16 → 17 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 29 → 30 → 31 → 33 → 34 → 35 → EXIT ; START → 1 → 4 → 10 → 12 → 14 → 15 → 16 → 18 → 19 → 21 → 23 → 25 → 27 → 28 → 29 → 33 → 35 → EXIT ; START → 1 → 2 → 4 → 5 → 6 → 7 → 8 → 6 → 9 → 10 → 11 → 12 → 13 → 16 → 17 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 29 → 30 → 32 → 33 → 34 → 35 → EXIT ; START → 1 → 4 → 10 → 12 → 14 → 16 → 17 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 29 → 30 → 31 → 33 → 34 → 35 → EXIT ; START → 1 → 4 → 10 → 12 → 13 → 16 → 17 → 19 → 21 → 23 → 25 → 27 → 29 → 30 → 31 → 33 → 34 → 35 → EXIT` | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-002-WB-01 | P1 | `test_submission_orga_form_init_new_and_existing_branches` | event = _make_orga_event(tags=['tag1'], content_locales=('en', 'de')); new_instance = Submission(state=SubmissionStates.SUBMITTED); form_new = SubmissionOrgaForm(event=event, instance=new_instance) (+7 thiết lập) | assert 'state' in form_new.fields; assert all((choice[0] != SubmissionStates.DRAFT for choice in form_new.fields['state'].choices)); assert form_new.fields['state'].initial == SubmissionStates.SUBMITTED (+13 assert) | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) | Pass |
