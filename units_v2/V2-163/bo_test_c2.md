# V2-163 · `error_view` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/errors.py` (dòng 106–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_163_error_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-163-WB-01 | `START → 1 → 3 → 5 → EXIT` | L109→L111 (Sai); L111→L113 (Sai) |
| P2 | V2-163-WB-02 | `START → 1 → 3 → 4 → EXIT` | L109→L111 (Sai); L111→L112 (Đúng) |
| P3 | V2-163-WB-03 | `START → 1 → 2 → EXIT` | L109→L110 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-163-WB-01 | P1 | `test_V2_163_c2_4xx_returns_wrapper_calling_handler[400-handle_400-SuspiciousOperation]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_163_error_view.py` | L109→L111 (Sai); L111→L113 (Sai) | Pass |
| V2-163-WB-02 | P2 | `test_V2_163_c2_500_returns_handle_500` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_163_error_view.py` | L109→L111 (Sai); L111→L112 (Đúng) | Pass |
| V2-163-WB-03 | P3 | `test_V2_163_c2_csrf_4031_returns_handle_csrf_failure` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_163_error_view.py` | L109→L110 (Đúng) | Pass |
