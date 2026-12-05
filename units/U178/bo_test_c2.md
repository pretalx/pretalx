# U178 · `InfoForm.clean_additional_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 284–308)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U178_InfoForm_clean_additional_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U178-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → EXIT` | L286→L287 (Đúng); L286→L288 (Sai); L288→L292 (Đúng); L288→L301 (Sai); L304→L305 (Đúng); L304→L308 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U178-WB-01 | P1 | Kịch bản dựng trong test: info form clean additional speaker branches | assert form.clean_additional_speaker() == []; assert limit_calls == []; assert form.clean_additional_speaker() == ["a@example.com", "b@example.com"]; … (+4 assert) | L286→L287 (Đúng); L286→L288 (Sai); L288→L292 (Đúng); L288→L301 (Sai); L304→L305 (Đúng); L304→L308 (Sai) | Pass |
