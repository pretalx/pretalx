# U067 · `SubmissionOrgaForm._configure_attendee_signup_required` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 419–454)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U067_SubmissionOrgaForm__configure_attendee_signup_required.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U067-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → EXIT` | L420→L421 (Đúng); L420→L423 (Sai); L424→L425 (Đúng); L424→L426 (Sai); L443→L447 (Đúng); L443→L448 (Sai); L448→L452 (Đúng); L448→L454 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U067-WB-01 | P1 | Kịch bản dựng trong test: submission orga form configure attendee signup required branches | assert "attendee_signup_required" not in form.fields; assert form.initial["attendee_signup_required"] == expected; assert len(field.choices) == 3 | L420→L421 (Đúng); L420→L423 (Sai); L424→L425 (Đúng); L424→L426 (Sai); L443→L447 (Đúng); L443→L448 (Sai); L448→L452 (Đúng); L448→L454 (Sai) | Pass |
