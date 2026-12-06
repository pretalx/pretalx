# V2-068 · `get_line_parts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_068_get_line_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-068-WB-01 | `START → 1 → 2 → 10 → EXIT` | L114→L115 (Đúng) |
| P2 | V2-068-WB-02 | `START → 1 → 3 → 4 → 10 → EXIT` | L114→L116 (Sai); L116→L117 (Đúng) |
| P3 | V2-068-WB-03 | `START → 1 → 3 → 5 → 6 → 10 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) |
| P4 | V2-068-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng) |
| P5 | V2-068-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L123 (Sai) |
| P6 | V2-068-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-068-WB-01 | P1 | `test_get_line_parts_decision_branches[False-True-False-False-True-False-\u251c]` | Tham số (start1, start2, end1, end2, run1, run2, expected) = (False, True, False, False, True, False, '├'); result = ascii_schedule.get_line_parts(start1, start2, end1, end2, run1, run2, fill_char=… | assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L115 (Đúng) | Pass |
| V2-068-WB-02 | P2 | `test_get_line_parts_decision_branches[True-False-False-False-False-True-\u2524]` | Tham số (start1, start2, end1, end2, run1, run2, expected) = (True, False, False, False, False, True, '┤'); result = ascii_schedule.get_line_parts(start1, start2, end1, end2, run1, run2, fill_char=… | assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L117 (Đúng) | Pass |
| V2-068-WB-03 | P3 | `test_get_line_parts_decision_branches[True-False-False-False-False-False-None]` | Tham số (start1, start2, end1, end2, run1, run2, expected) = (True, False, False, False, False, False, None); result = ascii_schedule.get_line_parts(start1, start2, end1, end2, run1, run2, fill_char=… | assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) | Pass |
| V2-068-WB-04 | P4 | `test_get_line_parts_decision_branches[False-False-False-False-True-False-\u2502]` | Tham số (start1, start2, end1, end2, run1, run2, expected) = (False, False, False, False, True, False, UD); result = ascii_schedule.get_line_parts(start1, start2, end1, end2, run1, run2, fill_char=… | assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng) | Pass |
| V2-068-WB-05 | P5 | `test_get_line_parts_decision_branches[False-False-False-False-False-False--]` | Tham số (start1, start2, end1, end2, run1, run2, expected) = (False, False, False, False, False, False, '-'); result = ascii_schedule.get_line_parts(start1, start2, end1, end2, run1, run2, fill_char=… | assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L123 (Sai) | Pass |
| V2-068-WB-06 | P6 | `test_draw_dt_line_fills_idle_middle_room` | rooms = ['First', 'Middle', 'Last']; talk = SimpleNamespace(pk=1); result = ascii_schedule.draw_dt_line(datetime(2025, 1, 1, 10, 5), False, {room: None for … | assert 'CARD' in result; assert ' ' * 4 in result | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) | Pass |
