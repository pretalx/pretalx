# U059 · `draw_dt_line` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 127–182)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U059_draw_dt_line.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U059-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 6 → 12 → 7 → 9 → 11 → 12 → 14 → 16 → EXIT` | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L168 (Sai); L168→L171 (Sai); L176→L178 (Sai); L178→L181 (Sai) |
| P2 | U059-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 6 → 12 → 7 → 8 → 7 → 9 → 10 → 12 → 13 → EXIT` | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L167 (Đúng); L166→L168 (Sai); L168→L169 (Đúng); L176→L177 (Đúng) |
| P3 | U059-WB-03 | `START → 1 → 2 → 1 → 3 → 4 → 6 → 12 → 13 → 12 → 14 → 15 → EXIT` | L143→L144 (Đúng); L143→L147 (Sai); L147→L148 (Đúng); L152→L173 (thoát vòng lặp); L176→L177 (Đúng); L176→L178 (Sai); L178→L179 (Đúng) |
| P4 | U059-WB-04 | `START → 1 → 3 → 5 → 6 → 12 → 14 → 16 → EXIT` | L143→L147 (Sai); L147→L150 (Sai); L152→L173 (thoát vòng lặp); L176→L178 (Sai); L178→L181 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U059-WB-01 | P1 | Kịch bản dựng trong test: fills idle middle room | assert "CARD" in result; assert " " * 4 in result | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L168 (Sai); L168→L171 (Sai); L176→L178 (Sai); L178→L181 (Sai) | Pass |
| U059-WB-02 | P2 | Kịch bản dựng trong test: handles running and ending events in other rooms | assert "FIRST" in result; assert "SECOND" in result | L143→L147 (Sai); L147→L148 (Đúng); L152→L153 (lặp); L152→L173 (thoát vòng lặp); L166→L167 (Đúng); L166→L168 (Sai); L168→L169 (Đúng); L176→L177 (Đúng) | Pass |
| U059-WB-03 | P3 | Kịch bản dựng trong test: draw grid for day renders talk schedule | assert "Room" in result; assert "10:00" in result; assert "Talk" in result | L143→L144 (Đúng); L143→L147 (Sai); L147→L148 (Đúng); L152→L173 (thoát vòng lặp); L176→L177 (Đúng); L176→L178 (Sai); L178→L179 (Đúng) | Pass |
| U059-WB-04 | P4 | is_tick=False; starting=False; running=False; ending=False | assert result.startswith("10:00 --" if is_tick else " " * 8); assert "CARD" in result; assert result.endswith(" " * 5) | L143→L147 (Sai); L147→L150 (Sai); L152→L173 (thoát vòng lặp); L176→L178 (Sai); L178→L181 (Sai) | Pass |
