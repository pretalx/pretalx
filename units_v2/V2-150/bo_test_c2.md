# V2-150 · `default_activitylog_display` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 474–484)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_150_default_activitylog_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-150-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L475→L476 (Đúng); L479→L482 (Đúng) |
| P2 | V2-150-WB-02 | `START → 1 → 2 → 3 → 5 → EXIT` | L475→L476 (Đúng); L479→L483 (Sai) |
| P3 | V2-150-WB-03 | `START → 1 → 5 → EXIT` | L475→L483 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-150-WB-01 | P1 | `test_c2_template_found_and_data_matches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_150_default_activitylog_display.py` | L475→L476 (Đúng); L479→L482 (Đúng) | Pass |
| V2-150-WB-02 | P2 | `test_c2_template_found_but_data_invalid_or_missing_keys` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_150_default_activitylog_display.py` | L475→L476 (Đúng); L479→L483 (Sai) | Pass |
| V2-150-WB-03 | P3 | `test_c2_template_not_found_alias_and_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_150_default_activitylog_display.py` | L475→L483 (Sai) | Pass |
