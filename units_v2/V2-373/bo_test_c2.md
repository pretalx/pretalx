# V2-373 · `get_full_notifications` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/notifications.py` (dòng 37–48)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_373_get_full_notifications.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-373-WB-01 | `START → 1 → 3 → EXIT` | L41→L43 (Sai) |
| P2 | V2-373-WB-02 | `START → 1 → 2 → EXIT` | L41→L42 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-373-WB-01 | P1 | `test_get_full_notifications_filters_scheduled_talks_for_speaker` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_373_get_full_notifications.py` | L41→L43 (Sai) | Pass |
| V2-373-WB-02 | P2 | `test_get_full_notifications_returns_empty_without_schedule_or_speaker[None-speaker0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_373_get_full_notifications.py` | L41→L42 (Đúng) | Pass |
