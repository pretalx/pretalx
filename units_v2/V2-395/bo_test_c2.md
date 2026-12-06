# V2-395 · `Submission.score_categories` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 626–633)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_395_Submission_score_categories.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-395-WB-01 | `START → 1 → 2 → 3 → EXIT` | L629→L630 (Đúng) |
| P2 | V2-395-WB-02 | `START → 1 → 3 → EXIT` | L629→L631 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-395-WB-01 | P1 | `test_V2_395_C2_L629_true_track_present` | track = object(); sub, score_categories, filtered_qs, ordered_qs = _make_submission(track); result = Submission.score_categories.func(sub) (+1 thiết lập) | assert result is ordered_qs; score_categories.filter.assert_called_once_with(expected_q, active=True); filtered_qs.order_by.assert_called_once_with('id') | L629→L630 (Đúng) | Pass |
| V2-395-WB-02 | P2 | `test_V2_395_C2_L629_false_track_none` | sub, score_categories, filtered_qs, ordered_qs = _make_submission(None); result = Submission.score_categories.func(sub) | assert result is ordered_qs; score_categories.filter.assert_called_once_with(models.Q(limit_tracks__isnull=True), active=True); filtered_qs.order_by.assert_called_once_with('id') | L629→L631 (Sai) | Pass |
