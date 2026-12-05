# V2-357 · `SubmissionStats.raw_submission_timeline_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-357-WB-01 | `START → 1 → 2 → EXIT` | L1100→L1101 (Đúng) |
| P2 | V2-357-WB-02 | `START → 1 → EXIT` | L1100→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-357-WB-01 | P1 | `test_V2_357_c2_multiple_dates_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_357_SubmissionStats_raw_submission_timeline_data.py` | L1100→L1101 (Đúng) | Pass |
| V2-357-WB-02 | P2 | `test_V2_357_c2_single_or_zero_dates_false_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_357_SubmissionStats_raw_submission_timeline_data.py` | L1100→thoát hàm (Sai) | Pass |
