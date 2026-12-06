# V2-022 · `check_access_permissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_022_check_access_permissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-022-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L25→L26 (Đúng); L28→L29 (Đúng) |
| P2 | V2-022-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) |
| P3 | V2-022-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 12 → 13 → 9 → 14 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) |
| P4 | V2-022-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 9 → 14 → EXIT` | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-022-WB-01 | P1 | `test_check_access_permissions_raises_when_no_team_can_change_teams` | excluded = _team(pk=1, can_change_teams=True); remaining = _team(pk=2, can_change_teams=False); organiser = _organiser([excluded, remaining]) (+1 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)) | L25→L26 (Đúng); L28→L29 (Đúng) | Pass |
| V2-022-WB-02 | P2 | `test_check_access_permissions_raises_when_event_has_no_covering_team` | event = SimpleNamespace(name='Conf'); team = _team(pk=1, can_change_teams=True, all_events=False, limit_events=[]); organiser = _organiser([team], events=[event]) (+1 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'Conf' in str(exc_info.value) | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L55→L56 (Đúng) | Pass |
| V2-022-WB-03 | P3 | `test_check_access_permissions_collects_soft_warnings` | event = SimpleNamespace(name='Conf'); team = _team(pk=1, can_change_teams=True, can_create_events=False, can_change_organiser_s…; organiser = _organiser([team], events=[event]) (+2 thiết lập) | assert codes == ['no_can_create_events', 'no_can_change_organiser_settings', 'no_can_change_event_settings'] | L25→L27 (Sai); L28→L34 (Sai); L34→L35 (Đúng); L41→L42 (Đúng); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L64 (Đúng) | Pass |
| V2-022-WB-04 | P4 | `test_check_access_permissions_returns_empty_warnings_when_fully_covered` | event = SimpleNamespace(name='Conf'); team = _team(pk=1, can_change_teams=True, can_create_events=True, can_change_organiser_se…; organiser = _organiser([team], events=[event]) | assert check_access_permissions(organiser) == [] | L25→L27 (Sai); L28→L34 (Sai); L34→L41 (Sai); L41→L51 (Sai); L51→L52 (lặp); L51→L74 (thoát vòng lặp); L55→L63 (Sai); L63→L51 (Sai) | Pass |
