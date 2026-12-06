# V2-027 · `compute_signup_warnings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 353–449)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-027-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 10 → 6 → 7 → 6 → 8 → 4 → 8 → 9 → 11 → 12 → 13 → 14 → 15 → 16 → 15 → 17 → EXIT` | L377→L378 (lặp); L377→L381 (thoát vòng lặp); L396→L397 (lặp); L396→L424 (thoát vòng lặp); L404→L405 (Đúng); L404→L415 (Sai); L415→L396 (Sai); L415→L416 (Đúng); L425→L426 (Đúng); L438→L439 (Đúng); L442→L443 (lặp); L442→L449 (thoát vòng lặp) |
| P2 | V2-027-WB-02 | `START → 1 → 3 → 4 → 10 → 11 → 17 → EXIT` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L449 (Sai) |
| P3 | V2-027-WB-03 | `START → 1 → 3 → 4 → 10 → 11 → 12 → 13 → 17 → EXIT` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L449 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-027-WB-01 | P1 | `test_c2_all_loops_and_both_conditions_true_and_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_027_compute_signup_warnings.py` | L377→L378 (lặp); L377→L381 (thoát vòng lặp); L396→L397 (lặp); L396→L424 (thoát vòng lặp); L404→L405 (Đúng); L404→L415 (Sai); L415→L396 (Sai); L415→L416 (Đúng); L425→L426 (Đúng); L438→L439 (Đúng); L442→L443 (lặp); L442→L449 (thoát vòng lặp) | Pass |
| V2-027-WB-02 | P2 | `test_c2_empty_loops_and_no_previous` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_027_compute_signup_warnings.py` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L449 (Sai) | Pass |
| V2-027-WB-03 | P3 | `test_c2_previous_no_dropped_ids` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_027_compute_signup_warnings.py` | L377→L381 (thoát vòng lặp); L396→L424 (thoát vòng lặp); L425→L426 (Đúng); L438→L449 (Sai) | Pass |
