# V2-053 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 56–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_053_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 20`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-053-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 8 → 9 → 8 → 10 → 11 → EXIT` | L63→L68 (Sai); L74→L75 (lặp); L74→L85 (thoát vòng lặp); L75→L74 (Sai); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L114 (Đúng) |
| P2 | V2-053-WB-02 | `START → 1 → 2 → 8 → 9 → 8 → 10 → 12 → EXIT` | L63→L64 (Đúng); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L115 (Sai) |
| P3 | V2-053-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L63→L68 (Sai); L74→L75 (lặp); L75→L76 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-053-WB-01 | P1 | `test_handle_non_interactive_validation_error_exits` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_053_Command_handle.py` | L63→L68 (Sai); L74→L75 (lặp); L74→L85 (thoát vòng lặp); L75→L74 (Sai); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L114 (Đúng) | Pass |
| V2-053-WB-02 | P2 | `test_handle_interactive_retries_validation_error_and_succeeds` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_053_Command_handle.py` | L63→L64 (Đúng); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L115 (Sai) | Pass |
| V2-053-WB-03 | P3 | `test_handle_non_interactive_missing_env_var_exits` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_053_Command_handle.py` | L63→L68 (Sai); L74→L75 (lặp); L75→L76 (Đúng) | Pass |
