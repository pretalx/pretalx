# V2-392 · `Submission.integer_uuid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 508–529)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_392_Submission_integer_uuid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-392-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L526→L527 (lặp); L526→L529 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-392-WB-01 | P1 | `test_submission_integer_uuid_encodes_code_and_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_392_Submission_integer_uuid.py` | L526→L527 (lặp); L526→L529 (thoát vòng lặp) | Pass |
