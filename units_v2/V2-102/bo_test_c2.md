# V2-102 · `FormFlowStep.get_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 157–178)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_102_FormFlowStep_get_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B8', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B4', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-102-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 5 → 6 → EXIT` | L159→L170 (Sai); L171→L172 (lặp); L171→L174 (thoát vòng lặp); L172→L171 (Sai); L172→L173 (Đúng) |
| P2 | V2-102-WB-02 | `START → 1 → 2 → EXIT` | L159→L160 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-102-WB-01 | P1 | `test_c2_branch_post_loop_true_and_false_conditions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_102_FormFlowStep_get_form.py` | L159→L170 (Sai); L171→L172 (lặp); L171→L174 (thoát vòng lặp); L172→L171 (Sai); L172→L173 (Đúng) | Pass |
| V2-102-WB-02 | P2 | `test_c2_branch_get_and_from_storage_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_102_FormFlowStep_get_form.py` | L159→L160 (Đúng) | Pass |
