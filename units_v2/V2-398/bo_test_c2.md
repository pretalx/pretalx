# V2-398 · `can_view_reviews` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 133–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_398_can_view_reviews.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-398-WB-01 | `START → 1 → 2 → EXIT` | L134→L135 (Đúng) |
| P2 | V2-398-WB-02 | `START → 1 → 3 → EXIT` | L134→L136 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-398-WB-01 | P1 | `test_V2_398_C2_L134_true_can_view_all_reviews` | Gọi `test_V2_398_C2_L134_true_can_view_all_reviews` | assert can_view_reviews(SimpleNamespace(pk=1), SimpleNamespace()) is True | L134→L135 (Đúng) | Pass |
| V2-398-WB-02 | P2 | `test_V2_398_C2_L134_false_after_review_checks` | user = SimpleNamespace(pk=1); phase_ok = SimpleNamespace(can_see_other_reviews='after_review'); phase_no = SimpleNamespace(can_see_other_reviews='never') | assert can_view_reviews(user, _make_submission(None, has_review=True)) is False; assert can_view_reviews(user, _make_submission(phase_no, has_review=True)) is False; assert can_view_reviews(user, _make_submission(phase_… | L134→L136 (Sai) | Pass |
