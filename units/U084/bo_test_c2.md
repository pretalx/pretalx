# U084 · `ReviewScoreCategoryForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 196–219)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U084_ReviewScoreCategoryForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U084-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 6 → 4 → 3 → 4 → 5 → EXIT` | L213→L214 (Đúng); L215→L216 (lặp); L215→L218 (thoát vòng lặp); L216→L215 (Sai); L216→L217 (Đúng) |
| P2 | U084-WB-02 | `START → 1 → 7 → EXIT` | L213→L219 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U084-WB-01 | P1 | Kịch bản dựng trong test: review score category form clean flags duplicate values | assert "value_1" in form.errors; assert "value_2" in form.errors; assert "value_3" not in form.errors; … (+1 assert) | L213→L214 (Đúng); L215→L216 (lặp); L215→L218 (thoát vòng lặp); L216→L215 (Sai); L216→L217 (Đúng) | Pass |
| U084-WB-02 | P2 | Kịch bản dựng trong test: review score category form clean ignores unlabelled and none | assert result["value_1"] == 1; assert form.errors == {} | L213→L219 (Sai) | Pass |
