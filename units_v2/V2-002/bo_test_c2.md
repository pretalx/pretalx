# V2-002 · `SubmissionOrgaForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 320–417)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_002_SubmissionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 37`, `E = 53`, `V(G) = 18`, `C2 = 34/34 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-002-WB-01 | `START → 1 → 2 → 1 → 5 → 3 → 4 → 3 → 5 → 6 → 5 → 12 → 7 → 8 → 7 → 11 → 9 → 7 → 9 → 10 → 13 → 14 → 13 → 15 → 16 → 15 → 17 → 18 → 17 → 19 → 20 → 19 → 21 → 22 → 23 → 22 → 24 → 25 → 24 → 26 → 27 → 26 → 28 → 29 → 28 → 30 → 31 → 30 → 32 → 33 → 32 → 36 → 33 → 34 → 33 → 35 → 36 → 37 → 36 → 38 → EXIT` | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-002-WB-01 | P1 | `test_submission_orga_form_init_new_and_existing_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_002_SubmissionOrgaForm___init.py` | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) | Pass |
