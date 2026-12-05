# U312 · `draw_ascii_schedule` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 249–252)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U312_draw_ascii_schedule.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U312-WB-01 | `START → 1 → 2 → EXIT` | L250→L251 (Đúng) |
| P2 | U312-WB-02 | `START → 1 → 3 → EXIT` | L250→L252 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U312-WB-01 | P1 | output_format='list' | expected='list output' ¦ assert result == expected; assert calls == [("list", [])]; assert calls == [("grid", [], 20)] | L250→L251 (Đúng) | Pass |
| U312-WB-02 | P2 | output_format='table' | expected='grid output' ¦ assert result == expected; assert calls == [("list", [])]; assert calls == [("grid", [], 20)] | L250→L252 (Sai) | Pass |
