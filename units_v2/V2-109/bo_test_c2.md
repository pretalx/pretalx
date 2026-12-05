# V2-109 · `get_event_access_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 121–150)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_109_get_event_access_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-109-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L126→L129 (Sai); L131→L147 (Sai); L147→L148 (Đúng) |
| P2 | V2-109-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 8 → EXIT` | L126→L129 (Sai); L131→L141 (Đúng); L147→L149 (Sai) |
| P3 | V2-109-WB-03 | `START → 1 → 2 → EXIT` | L126→L127 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-109-WB-01 | P1 | `test_c2_condition_false_sets_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_109_get_event_access_user.py` | L126→L129 (Sai); L131→L147 (Sai); L147→L148 (Đúng) | Pass |
| V2-109-WB-02 | P2 | `test_c2_condition_true_success_authenticated` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_109_get_event_access_user.py` | L126→L129 (Sai); L131→L141 (Đúng); L147→L149 (Sai) | Pass |
| V2-109-WB-03 | P3 | `test_c2_cached_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_109_get_event_access_user.py` | L126→L127 (Đúng) | Pass |
