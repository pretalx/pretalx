# U124 · `QuestionOrgaForm._get_pending_option_count` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 484–496)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U124-WB-01 | `START → 1 → 2 → 3 → EXIT` | L486→L487 (Đúng); L487→L488 (Đúng) |
| P2 | U124-WB-02 | `START → 1 → 5 → 6 → EXIT` | L486→L490 (Sai); L490→L491 (Đúng) |
| P3 | U124-WB-03 | `START → 1 → 2 → 4 → EXIT` | L486→L487 (Đúng); L487→L489 (Sai) |
| P4 | U124-WB-04 | `START → 1 → 5 → 7 → EXIT` | L486→L490 (Sai); L490→L492 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U124-WB-01 | P1 | pk=1; existing_count=3; cleaned_data={'options': ['a', 'b'], 'options_replace': True}; formset=None | expected=2 ¦ assert form._get_pending_option_count() == expected | L486→L487 (Đúng); L487→L488 (Đúng) | Pass |
| U124-WB-02 | P2 | pk=1; existing_count=4; cleaned_data={}; formset=None | expected=4 ¦ assert form._get_pending_option_count() == expected | L486→L490 (Sai); L490→L491 (Đúng) | Pass |
| U124-WB-03 | P3 | pk=1; existing_count=3; cleaned_data={'options': ['a', 'b'], 'options_replace': False}; formset=None | expected=5 ¦ assert form._get_pending_option_count() == expected | L486→L487 (Đúng); L487→L489 (Sai) | Pass |
| U124-WB-04 | P4 | pk=1; existing_count=4; cleaned_data={}; formset=namespace(is_valid=<function <lambda> at 0x00000229EA7A0180>, cleaned_data=[{'a… | expected=1 ¦ assert form._get_pending_option_count() == expected | L486→L490 (Sai); L490→L492 (Sai) | Pass |
