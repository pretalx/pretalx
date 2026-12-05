# U387 · `Schedule.previous_schedule` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U387-WB-01 | `START → 1 → 2 → EXIT` | L116→L117 (Đúng) |
| P2 | U387-WB-02 | `START → 1 → 3 → EXIT` | L116→L118 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U387-WB-01 | P1 | Kịch bản dựng trong test: with published filters earlier | assert result is prev; assert query.calls == [ ("exclude", {"pk": 2}), ("filter", {"published__lt": published}), ("order_by", ("-published",)), ] | L116→L117 (Đúng) | Pass |
| U387-WB-02 | P2 | Kịch bản dựng trong test: without published skips published filter | assert result is prev; assert query.calls == [ ("exclude", {"pk": 3}), ("order_by", ("-published",)), ] | L116→L118 (Sai) | Pass |
