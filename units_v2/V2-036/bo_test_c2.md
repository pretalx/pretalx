# V2-036 · `EventDashboardView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-036-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 9 → 10 → 12 → 13 → 15 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |
| P2 | V2-036-WB-02 | `START → 1 → 2 → 8 → 9 → 10 → 11 → 13 → 14 → EXIT` | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) |
| P3 | V2-036-WB-03 | `START → 1 → 3 → 4 → 8 → 10 → 12 → 13 → 15 → EXIT` | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) |
| P4 | V2-036-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 10 → 12 → 13 → 15 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-036-WB-01 | P1 | `test_dashboard_get_context_data_during_event[date_from0-date_to0-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_036_EventDashboardView_get_context_data.py` | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-02 | P2 | `test_dashboard_get_context_data_before_event_with_talks_and_speakers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_036_EventDashboardView_get_context_data.py` | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) | Pass |
| V2-036-WB-03 | P3 | `test_dashboard_get_context_data_after_event_no_talks_no_submissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_036_EventDashboardView_get_context_data.py` | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-04 | P4 | `test_dashboard_get_context_data_during_event[date_from1-date_to1-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_036_EventDashboardView_get_context_data.py` | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
