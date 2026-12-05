# U309 · `Submission.integer_uuid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 508–529)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U309_Submission_integer_uuid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U309-WB-01 | `START → 2 → 3 → 2 → 4 → EXIT` | L526→L527 (lặp); L526→L529 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U309-WB-01 | P1 | Kịch bản dựng trong test: encodes code and empty | assert Submission.integer_uuid.func(empty_sub) == 0; assert Submission.integer_uuid.func(coded_sub) == base - 1 | L526→L527 (lặp); L526→L529 (thoát vòng lặp) | Pass |
