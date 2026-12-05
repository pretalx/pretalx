# U101 · `get_line_parts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U101_get_line_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U101-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) |
| P2 | U101-WB-02 | `START → 1 → 2 → EXIT` | L114→L115 (Đúng) |
| P3 | U101-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) |
| P4 | U101-WB-04 | `START → 1 → 3 → 4 → EXIT` | L114→L116 (Sai); L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U101-WB-01 | P1 | Kịch bản dựng trong test: draw dt line fills idle middle room | assert "CARD" in result; assert " " * 4 in result | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) | Pass |
| U101-WB-02 | P2 | start1=False; start2=True; end1=False; end2=False; run1=True; run2=False | expected='├' ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L115 (Đúng) | Pass |
| U101-WB-03 | P3 | start1=True; start2=False; end1=False; end2=False; run1=False; run2=False | expected=None ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) | Pass |
| U101-WB-04 | P4 | start1=True; start2=False; end1=False; end2=False; run1=False; run2=True | expected='┤' ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L117 (Đúng) | Pass |
