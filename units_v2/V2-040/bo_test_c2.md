# V2-040 · `User.get_events_with_any_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 289–311)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_040_User_get_events_with_any_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-040-WB-01 | `START → 1 → 2 → EXIT` | L290→L291 (Đúng) |
| P2 | V2-040-WB-02 | `START → 1 → 3 → 12 → EXIT` | L290→L293 (Sai); L293→L304 (Sai) |
| P3 | V2-040-WB-03 | `START → 1 → 3 → 4 → 5 → 11 → EXIT` | L290→L293 (Sai); L293→L294 (Đúng); L295→L302 (thoát vòng lặp) |
| P4 | V2-040-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 5 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 9 → 5 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 7 → 5 → 11 → EXIT ; START → 1 → 3 → 4 → 5 → 6 → 9 → 10 → 9 → 5 → 11 → EXIT` | L290→L293 (Sai); L293→L294 (Đúng); L295→L296 (lặp); L295→L302 (thoát vòng lặp); L296→L297 (Đúng); L296→L300 (Sai); L297→L295 (thoát vòng lặp); L297→L298 (lặp); L300→L295 (thoát vòng lặp); L300→L301 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-040-WB-01 | P1 | `test_c2_L290_true_admin` | sentinel = object(); u = SimpleNamespace(is_administrator=True) | assert User.get_events_with_any_permission(u) is sentinel | L290→L291 (Đúng) | Pass |
| V2-040-WB-02 | P2 | `test_c2_L290_false_L293_false_db_query` | sentinel = object(); teams = SimpleNamespace(filter=lambda **kw: SimpleNamespace(values_list=lambda *a, **k: […; u = SimpleNamespace(is_administrator=False, teams=teams) | assert User.get_events_with_any_permission(u) is sentinel | L290→L293 (Sai); L293→L304 (Sai) | Pass |
| V2-040-WB-03 | P3 | `test_c2_L293_true_L295_exit_zero_teams` | u = SimpleNamespace(is_administrator=False, _prefetched_objects_cache={'teams': []}, team… | assert list(User.get_events_with_any_permission(u)) == [] | L290→L293 (Sai); L293→L294 (Đúng); L295→L302 (thoát vòng lặp) | Pass |
| V2-040-WB-04 | P4 | `test_c2_L295_loop_L296_true_and_false_inner_loops_0_and_1` | ev1, ev2 = (SimpleNamespace(pk=1), SimpleNamespace(pk=2)); teams = [_make_team(all_events=True, org_events=[]), _make_team(all_events=True, org_even…; u = SimpleNamespace(is_administrator=False, _prefetched_objects_cach… | assert list(User.get_events_with_any_permission(u)) == [ev1, ev2] | L290→L293 (Sai); L293→L294 (Đúng); L295→L296 (lặp); L295→L302 (thoát vòng lặp); L296→L297 (Đúng); L296→L300 (Sai); L297→L295 (thoát vòng lặp); L297→L298 (lặp); L300→L295 (thoát vòng lặp); L300→L301 (lặp) | Pass |
