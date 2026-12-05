# U197 · `SubmissionOrgaForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 474–499)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U197_SubmissionOrgaForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 10`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U197-WB-01 | `START → 3 → 4 → 3 → 5 → 6 → 5 → 7 → EXIT` | L483→L484 (Đúng); L483→L492 (Sai); L492→L493 (Đúng); L492→L499 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U197-WB-01 | P1 | Kịch bản dựng trong test: submission orga form clean branches | assert [field for field, _ in errors] == ["end", "start"]; assert [field for field, _ in errors] == ["room"]; assert errors == []; … (+1 assert) | L483→L484 (Đúng); L483→L492 (Sai); L492→L493 (Đúng); L492→L499 (Sai) | Pass |
