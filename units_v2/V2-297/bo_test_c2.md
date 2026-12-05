# V2-297 · `can_change_event_settings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/rules.py` (dòng 21–25)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_297_can_change_event_settings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-297-WB-01 | `START → 1 → 3 → EXIT` | L23→L25 (Sai) |
| P2 | V2-297-WB-02 | `START → 1 → 2 → EXIT` | L23→L24 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-297-WB-01 | P1 | `test_V2_297_C2_branch_L23_false_delegates_to_check_team_permission` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_297_can_change_event_settings.py` | L23→L25 (Sai) | Pass |
| V2-297-WB-02 | P2 | `test_V2_297_C2_branch_L23_true_guard_returns_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_297_can_change_event_settings.py` | L23→L24 (Đúng) | Pass |
