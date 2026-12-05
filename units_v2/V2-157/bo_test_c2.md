# V2-157 · `TemplateColumn.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 166–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_157_TemplateColumn___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-157-WB-01 | `START → 1 → 3 → 5 → EXIT` | L167→L169 (Sai); L169→L171 (Sai) |
| P2 | V2-157-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L167→L168 (Đúng); L169→L170 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-157-WB-01 | P1 | `test_c2_l167_false_and_l169_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_157_TemplateColumn___init.py` | L167→L169 (Sai); L169→L171 (Sai) | Pass |
| V2-157-WB-02 | P2 | `test_c2_l167_true_and_l169_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_157_TemplateColumn___init.py` | L167→L168 (Đúng); L169→L170 (Đúng) | Pass |
