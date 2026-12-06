# V2-376 · `Schedule.previous_schedule` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_376_Schedule_previous_schedule.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-376-WB-01 | `START → 1 → 2 → EXIT` | L116→L117 (Đúng) |
| P2 | V2-376-WB-02 | `START → 1 → 3 → EXIT` | L116→L118 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-376-WB-01 | P1 | `test_previous_schedule_with_published_filters_earlier` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_376_Schedule_previous_schedule.py` | L116→L117 (Đúng) | Pass |
| V2-376-WB-02 | P2 | `test_previous_schedule_without_published_skips_published_filter` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_376_Schedule_previous_schedule.py` | L116→L118 (Sai) | Pass |
