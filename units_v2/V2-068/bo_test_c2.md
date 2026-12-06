# V2-068 · `get_line_parts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_068_get_line_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-068-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) |
| P2 | V2-068-WB-02 | `START → 1 → 2 → EXIT` | L114→L115 (Đúng) |
| P3 | V2-068-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) |
| P4 | V2-068-WB-04 | `START → 1 → 3 → 4 → EXIT` | L114→L116 (Sai); L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-068-WB-01 | P1 | `test_draw_dt_line_fills_idle_middle_room` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_068_get_line_parts.py` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) | Pass |
| V2-068-WB-02 | P2 | `test_get_line_parts_decision_branches[False-True-False-False-True-False-\u251c]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_068_get_line_parts.py` | L114→L115 (Đúng) | Pass |
| V2-068-WB-03 | P3 | `test_get_line_parts_decision_branches[True-False-False-False-False-False-None]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_068_get_line_parts.py` | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) | Pass |
| V2-068-WB-04 | P4 | `test_get_line_parts_decision_branches[True-False-False-False-False-True-\u2524]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_068_get_line_parts.py` | L114→L116 (Sai); L116→L117 (Đúng) | Pass |
