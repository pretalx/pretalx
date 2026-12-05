# V2-176 · `TrackView.get_generic_title` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 721–729)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_176_TrackView_get_generic_title.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-176-WB-01 | `START → 1 → 3 → 4 → EXIT` | L722→L727 (Sai); L727→L728 (Đúng) |
| P2 | V2-176-WB-02 | `START → 1 → 2 → EXIT` | L722→L723 (Đúng) |
| P3 | V2-176-WB-03 | `START → 1 → 3 → 5 → EXIT` | L722→L727 (Sai); L727→L729 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-176-WB-01 | P1 | `test_V2_176_C2_02_instance_none_action_create_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_176_TrackView_get_generic_title.py` | L722→L727 (Sai); L727→L728 (Đúng) | Pass |
| V2-176-WB-02 | P2 | `test_V2_176_C2_01_instance_truthy_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_176_TrackView_get_generic_title.py` | L722→L723 (Đúng) | Pass |
| V2-176-WB-03 | P3 | `test_V2_176_C2_03_instance_none_action_other_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_176_TrackView_get_generic_title.py` | L722→L727 (Sai); L727→L729 (Sai) | Pass |
