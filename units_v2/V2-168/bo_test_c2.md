# V2-168 · `create_team_invite` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/team.py` (dòng 58–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_168_create_team_invite.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-168-WB-01 | `START → 1 → 3 → 4 → EXIT` | L59→L61 (Sai); L61→L62 (Đúng) |
| P2 | V2-168-WB-02 | `START → 1 → 2 → EXIT` | L59→L60 (Đúng) |
| P3 | V2-168-WB-03 | `START → 1 → 3 → 5 → EXIT` | L59→L61 (Sai); L61→L63 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-168-WB-01 | P1 | `test_c2_branch_not_member_invite_exists` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_168_create_team_invite.py` | L59→L61 (Sai); L61→L62 (Đúng) | Pass |
| V2-168-WB-02 | P2 | `test_c2_branch_member_exists` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_168_create_team_invite.py` | L59→L60 (Đúng) | Pass |
| V2-168-WB-03 | P3 | `test_c2_branch_not_member_not_invited` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_168_create_team_invite.py` | L59→L61 (Sai); L61→L63 (Sai) | Pass |
