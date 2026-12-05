# U125 · `ReviewScoreCategoryForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 221–239)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U125_ReviewScoreCategoryForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U125-WB-01 | `START → 2 → 3 → 2 → 7 → 3 → 2 → 3 → 4 → 5 → 4 → 6 → 7 → 8 → 7 → 10 → 8 → 7 → 8 → 9 → EXIT` | L223→L224 (lặp); L223→L234 (thoát vòng lặp); L225→L223 (Sai); L225→L226 (Đúng); L228→L229 (Đúng); L228→L231 (Sai); L234→L235 (lặp); L234→L239 (thoát vòng lặp); L237→L234 (Sai); L237→L238 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U125-WB-01 | P1 | Kịch bản dựng trong test: review score category form save updates deletes and creates | assert instance == "saved-cat"; assert deleted == [2]; assert saved == [(3, 4, "Four")]; … (+1 assert) | L223→L224 (lặp); L223→L234 (thoát vòng lặp); L225→L223 (Sai); L225→L226 (Đúng); L228→L229 (Đúng); L228→L231 (Sai); L234→L235 (lặp); L234→L239 (thoát vòng lặp); L237→L234 (Sai); L237→L238 (Đúng) | Pass |
