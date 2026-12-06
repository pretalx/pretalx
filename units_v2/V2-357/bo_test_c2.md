# V2-357 · `SubmissionStats.raw_submission_timeline_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-357-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → EXIT` | L1100→L1101 (Đúng) |
| P2 | V2-357-WB-02 | `START → 1 → EXIT` | L1100→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-357-WB-01 | P1 | `test_V2_357_c2_multiple_dates_true_branch` | view = SimpleNamespace(submissions=[SimpleNamespace(id=10), SimpleNamespace(id=11)], requ…; result = SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) | assert result == [{'x': '2026-06-01', 'y': 1}, {'x': '2026-06-02', 'y': 0}, {'x': '2026-06-03', 'y': 1}] | L1100→L1101 (Đúng) | Pass |
| V2-357-WB-02 | P2 | `test_V2_357_c2_single_or_zero_dates_false_branch` | view = SimpleNamespace(submissions=[SimpleNamespace(id=10)], request=SimpleNamespace(even… | assert SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) is None | L1100→thoát hàm (Sai) | Pass |
