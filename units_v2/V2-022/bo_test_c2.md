# V2-022 · `check_access_permissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_022_check_access_permissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-022-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 10 → 16 → 12 → 14 → 15 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) |
| P2 | V2-022-WB-02 | `START → 1 → 3 → 4 → 6 → 8 → 10 → 11 → 10 → 16 → 12 → 14 → 10 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) |
| P3 | V2-022-WB-03 | `START → 1 → 2 → 4 → 5 → EXIT` | L25→L26 (Đúng); L28→L29 (Đúng) |
| P4 | V2-022-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-022-WB-01 | P1 | `test_check_access_permissions_collects_soft_warnings` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_022_check_access_permissions.py` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) | Pass |
| V2-022-WB-02 | P2 | `test_check_access_permissions_returns_empty_warnings_when_fully_covered` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_022_check_access_permissions.py` | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) | Pass |
| V2-022-WB-03 | P3 | `test_check_access_permissions_raises_when_no_team_can_change_teams` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_022_check_access_permissions.py` | L25→L26 (Đúng); L28→L29 (Đúng) | Pass |
| V2-022-WB-04 | P4 | `test_check_access_permissions_raises_when_event_has_no_covering_team` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_022_check_access_permissions.py` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) | Pass |
