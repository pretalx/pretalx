# U003 · `SubmissionOrgaForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U003_SubmissionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 37`, `E = 53`, `V(G) = 18`, `C2 = 34/34 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U003-WB-01 | `START → 1 → 2 → 1 → 4 → 2 → 3 → 2 → 4 → 5 → 4 → 10 → 6 → 7 → 6 → 9 → 7 → 6 → 7 → 8 → 10 → 11 → 10 → 12 → 13 → 12 → 14 → 15 → 14 → 16 → 17 → 16 → 18 → 19 → 20 → 19 → 21 → 22 → 21 → 23 → 24 → 23 → 25 → 26 → 25 → 27 → 28 → 27 → 29 → 30 → 29 → 33 → 30 → 31 → 30 → 32 → 33 → 34 → 33 → 35 → EXIT` | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U003-WB-01 | P1 | Kịch bản dựng trong test: submission orga form init new and existing branches | assert "state" in form_new.fields; assert all( choice[0] != SubmissionStates.DRAFT for choice in form_new.fields["state"].choices ); assert form_new.fields["state"].initial == SubmissionStates.SUBMITTED; … (+13 assert) | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) | Pass |
