# V2-270 · `I18nStrJSONEncoder.default` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/serialize.py` (dòng 33–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_270_I18nStrJSONEncoder_default.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-270-WB-01 | `START → 1 → 2 → EXIT` | L34→L35 (Đúng) |
| P2 | V2-270-WB-02 | `START → 1 → 3 → EXIT` | L34→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-270-WB-01 | P1 | `test_c2_branch_L34_L35_lazy_i18n_string` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_270_I18nStrJSONEncoder_default.py` | L34→L35 (Đúng) | Pass |
| V2-270-WB-02 | P2 | `test_c2_branch_L34_L36_fallback_to_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_270_I18nStrJSONEncoder_default.py` | L34→L36 (Sai) | Pass |
