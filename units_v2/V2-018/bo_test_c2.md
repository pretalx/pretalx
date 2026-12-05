# U068 · `Answer.answer_string` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/question.py` (dòng 533–556)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U068_Answer_answer_string.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 27`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U068-WB-01 | `START → 1 → 3 → 9 → 10 → 11 → 10 → 12 → 13 → 12 → 14 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) |
| P2 | U068-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) |
| P3 | U068-WB-03 | `START → 1 → 3 → 9 → 16 → 17 → 16 → 18 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) |
| P4 | U068-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) |
| P5 | U068-WB-05 | `START → 1 → 3 → 4 → 5 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) |
| P6 | U068-WB-06 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U068-WB-01 | P1 | Kịch bản dựng trong test: date and datetime variants | assert Answer.answer_string.fget(date_obj); assert Answer.answer_string.fget(naive_dt_obj); assert Answer.answer_string.fget(aware_dt_obj); … (+1 assert) | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) | Pass |
| U068-WB-02 | P2 | boolean_answer=False | expected='No' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) | Pass |
| U068-WB-03 | P3 | Kịch bản dựng trong test: file and choice variants | assert Answer.answer_string.fget(with_file) == "/media/upload.pdf"; assert Answer.answer_string.fget(without_file) == ""; assert Answer.answer_string.fget(choices) == "Alpha, Beta" | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) | Pass |
| U068-WB-04 | P4 | boolean_answer=None | expected='' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) | Pass |
| U068-WB-05 | P5 | boolean_answer=True | expected='Yes' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) | Pass |
| U068-WB-06 | P6 | variant='number'; answer='42' | expected='42' ¦ assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |
