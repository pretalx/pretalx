# V2-009 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/shell.py` (dòng 59–141)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_009_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 32`, `V(G) = 11`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-009-WB-01 | `START → 1 → 3 → 7 → 9 → 10 → 12 → 13 → 15 → 16 → 18 → 19 → 20 → 21 → 22 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) |
| P2 | V2-009-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → EXIT` | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) |
| P3 | V2-009-WB-03 | `START → 1 → 3 → 7 → 9 → 10 → 12 → 13 → 15 → 16 → 18 → 19 → 21 → 23 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) |
| P4 | V2-009-WB-04 | `START → 1 → 3 → 7 → 9 → 10 → 11 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) |
| P5 | V2-009-WB-05 | `START → 1 → 3 → 7 → 9 → 10 → 12 → 13 → 15 → 16 → 17 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) |
| P6 | V2-009-WB-06 | `START → 1 → 3 → 7 → 9 → 10 → 12 → 13 → 14 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-009-WB-01 | P1 | `test_handle_interactive_ipython_style_and_cleanup` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) | Pass |
| V2-009-WB-02 | P2 | `test_handle_unsafe_disable_scopes_and_print_sql` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-009-WB-03 | P3 | `test_handle_interactive_python_interface_and_missing_startup_file` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) | Pass |
| V2-009-WB-04 | P4 | `test_handle_missing_event_flag_exits` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) | Pass |
| V2-009-WB-05 | P5 | `test_handle_skips_startup_when_no_startup_is_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) | Pass |
| V2-009-WB-06 | P6 | `test_handle_unknown_event_exits` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_009_Command_handle.py` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) | Pass |
