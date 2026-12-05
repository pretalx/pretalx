# U024 · `check_access_permissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U024_check_access_permissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U024-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 9 → 14 → 10 → 12 → 13 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) |
| P2 | U024-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 9 → 14 → 10 → 12 → 9 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) |
| P3 | U024-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L25→L26 (Đúng); L28→L29 (Đúng) |
| P4 | U024-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U024-WB-01 | P1 | Kịch bản dựng trong test: collects soft warnings | assert codes == [ "no_can_create_events", "no_can_change_organiser_settings", "no_can_change_event_settings", ] | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) | Pass |
| U024-WB-02 | P2 | Kịch bản dựng trong test: returns empty warnings when fully covered | assert check_access_permissions(organiser) == [] | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) | Pass |
| U024-WB-03 | P3 | Kịch bản dựng trong test: raises when no team can change teams | ném ValidationError | L25→L26 (Đúng); L28→L29 (Đúng) | Pass |
| U024-WB-04 | P4 | Kịch bản dựng trong test: raises when event has no covering team | assert "Conf" in str(exc_info.value); ném ValidationError | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) | Pass |
