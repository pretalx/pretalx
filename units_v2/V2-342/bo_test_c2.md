# V2-342 · `TeamView.invite_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 102–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_342_TeamView_invite_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-342-WB-01 | `START → 1 → 2 → EXIT` | L103→L104 (Đúng) |
| P2 | V2-342-WB-02 | `START → 1 → 3 → EXIT` | L103→L105 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-342-WB-01 | P1 | `test_c2_branch_L103_to_L104_true_invalid_action` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_342_TeamView_invite_form.py` | L103→L104 (Đúng) | Pass |
| V2-342-WB-02 | P2 | `test_c2_branch_L103_to_L105_false_bound_and_unbound` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_342_TeamView_invite_form.py` | L103→L105 (Sai) | Pass |
