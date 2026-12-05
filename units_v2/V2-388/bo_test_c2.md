# U308 · `ReviewScoreCategory.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/review.py` (dòng 60–65)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U308_ReviewScoreCategory_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U308-WB-01 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |
| P2 | U308-WB-02 | `START → 1 → 2 → EXIT` | L62→L65 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U308-WB-01 | P1 | is_independent=False; adding=False | expected_calls=0 ¦ assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |
| U308-WB-02 | P2 | is_independent=True; adding=False | expected_calls=1 ¦ assert len(calls) == expected_calls; assert calls[0] is category | L62→L65 (Đúng) | Pass |
