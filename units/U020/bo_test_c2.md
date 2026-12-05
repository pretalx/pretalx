# U020 · `draw_grid_for_day` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 185–234)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U020_draw_grid_for_day.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U020-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 6 → EXIT` | L190→L193 (Sai); L205→L208 (lặp); L205→L234 (thoát vòng lặp) |
| P2 | U020-WB-02 | `START → 1 → 2 → EXIT` | L190→L191 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U020-WB-01 | P1 | Kịch bản dựng trong test: renders talk schedule | assert "Room" in result; assert "10:00" in result; assert "Talk" in result | L190→L193 (Sai); L205→L208 (lặp); L205→L234 (thoát vòng lặp) | Pass |
| U020-WB-02 | P2 | Kịch bản dựng trong test: returns none without talks | assert ascii_schedule.draw_grid_for_day({"rooms": [{"name": "Room", "talks": []}]}) is None | L190→L191 (Đúng) | Pass |
