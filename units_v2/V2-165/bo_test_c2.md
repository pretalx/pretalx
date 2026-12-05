# V2-165 · `OrgaCRUDView.get_reverse_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 796–802)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_165_OrgaCRUDView_get_reverse_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B5', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-165-WB-01 | `START → 1 → 3 → 5 → EXIT` | L798→L800 (Sai); L800→L802 (Sai) |
| P2 | V2-165-WB-02 | `START → 1 → 3 → 4 → EXIT` | L798→L800 (Sai); L800→L801 (Đúng) |
| P3 | V2-165-WB-03 | `START → 1 → 2 → EXIT` | L798→L799 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-165-WB-01 | P1 | `test_c2_branch_event_false_organiser_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_165_OrgaCRUDView_get_reverse_kwargs.py` | L798→L800 (Sai); L800→L802 (Sai) | Pass |
| V2-165-WB-02 | P2 | `test_c2_branch_event_false_organiser_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_165_OrgaCRUDView_get_reverse_kwargs.py` | L798→L800 (Sai); L800→L801 (Đúng) | Pass |
| V2-165-WB-03 | P3 | `test_c2_branch_event_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_165_OrgaCRUDView_get_reverse_kwargs.py` | L798→L799 (Đúng) | Pass |
