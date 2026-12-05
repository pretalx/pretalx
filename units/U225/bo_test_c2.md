# U225 · `ScheduleMixin.get_object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 59–72)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U225-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L61→L62 (Đúng); L69→L71 (Đúng) |
| P2 | U225-WB-02 | `START → 1 → 3 → 5 → EXIT` | L61→L68 (Sai); L69→L72 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U225-WB-01 | P1 | Kịch bản dựng trong test: schedule mixin get object falls back when version not found | assert result is current_schedule; assert result.event is event | L61→L62 (Đúng); L69→L71 (Đúng) | Pass |
| U225-WB-02 | P2 | Kịch bản dựng trong test: schedule mixin get object returns none without version or current | assert mixin.get_object() is None | L61→L68 (Sai); L69→L72 (Sai) | Pass |
