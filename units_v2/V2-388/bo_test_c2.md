# V2-388 · `ReviewScoreCategory.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/review.py` (dòng 60–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_388_ReviewScoreCategory_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-388-WB-01 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |
| P2 | V2-388-WB-02 | `START → 1 → 2 → EXIT` | L62→L65 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-388-WB-01 | P1 | `test_review_score_category_clean_branches[False-False-0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_388_ReviewScoreCategory_clean.py` | L62→thoát hàm (Sai) | Pass |
| V2-388-WB-02 | P2 | `test_review_score_category_clean_branches[True-False-1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_388_ReviewScoreCategory_clean.py` | L62→L65 (Đúng) | Pass |
