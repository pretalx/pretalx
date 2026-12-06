# V2-388 · `ReviewScoreCategory.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/review.py` (dòng 60–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_388_ReviewScoreCategory_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-388-WB-01 | `START → 1 → 2 → EXIT` | L62→L65 (Đúng) |
| P2 | V2-388-WB-02 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |
| P3 | V2-388-WB-03 | `START → 1 → EXIT` | L62→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-388-WB-01 | P1 | `test_review_score_category_clean_branches[True-False-1]` | Tham số (is_independent, adding, expected_calls) = (False, False, 0); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→L65 (Đúng) | Pass |
| V2-388-WB-02 | P2 | `test_review_score_category_clean_branches[False-False-0]` | Tham số (is_independent, adding, expected_calls) = (True, True, 0); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |
| V2-388-WB-03 | P3 | `test_review_score_category_clean_branches[True-True-0]` | Tham số (is_independent, adding, expected_calls) = (True, False, 1); calls = []; category = ReviewScoreCategory(is_independent=is_independent); category._state.adding = adding (+1 thiết lập) | assert len(calls) == expected_calls; assert calls[0] is category | L62→thoát hàm (Sai) | Pass |
