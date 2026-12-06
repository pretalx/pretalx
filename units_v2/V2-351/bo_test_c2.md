# V2-351 · `SubmissionDelete.action_object_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 331–334)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_351_SubmissionDelete_action_object_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-351-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L332→L333 (Đúng); L332→L334 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-351-WB-01 | P1 | `test_submission_delete_action_object_name` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_351_SubmissionDelete_action_object_name.py` | L332→L333 (Đúng); L332→L334 (Sai) | Pass |
