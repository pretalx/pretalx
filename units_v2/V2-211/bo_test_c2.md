# V2-211 · `DocumentedI18nField.to_representation` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_211_DocumentedI18nField_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-211-WB-01 | `START → 1 → 3 → EXIT` | L34→L36 (Sai) |
| P2 | V2-211-WB-02 | `START → 1 → 2 → EXIT` | L34→L35 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-211-WB-01 | P1 | `test_V2_211_C2_branch_L34_false_no_override_calls_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_211_DocumentedI18nField_to_representation.py` | L34→L36 (Sai) | Pass |
| V2-211-WB-02 | P2 | `test_V2_211_C2_branch_L34_true_override_locale_returns_str` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_211_DocumentedI18nField_to_representation.py` | L34→L35 (Đúng) | Pass |
