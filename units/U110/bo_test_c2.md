# U110 · `QuestionOrgaForm.clean_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 463–482)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U110-WB-01 | `START → 1 → 3 → EXIT` | L466→L468 (Sai) |
| P2 | U110-WB-02 | `START → 1 → 2 → EXIT` | L466→L467 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U110-WB-01 | P1 | payload=b'First\n\n  Second  \n' | expected=['First', 'Second'] ¦ assert form.clean_options() == expected | L466→L468 (Sai) | Pass |
| U110-WB-02 | P2 | Kịch bản dựng trong test: question orga form clean options none | assert form.clean_options() is None | L466→L467 (Đúng) | Pass |
