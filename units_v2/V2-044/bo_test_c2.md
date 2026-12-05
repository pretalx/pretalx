# V2-044 · `CfPFlow.get_config` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 67–80)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_044_CfPFlow_get_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B8', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'lặp'}, {'from': 'B6', 'to': 'B8', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B6', 'label': ''}, {'from': 'B8', 'to': 'B10', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-044-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 7 → 9 → 10 → EXIT` | L68→L69 (Đúng); L70→L73 (Sai); L75→L76 (Đúng); L76→L77 (lặp); L76→L78 (thoát vòng lặp); L78→L79 (Đúng) |
| P2 | V2-044-WB-02 | `START → 1 → 3 → 5 → 6 → 9 → 11 → EXIT` | L68→L70 (Sai); L70→L73 (Sai); L75→L78 (Sai); L78→L80 (Sai) |
| P3 | V2-044-WB-03 | `START → 1 → 3 → 4 → EXIT` | L68→L70 (Sai); L70→L71 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-044-WB-01 | P1 | `test_c2_json_str_steps_loop_2_and_json_compat_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_044_CfPFlow_get_config.py` | L68→L69 (Đúng); L70→L73 (Sai); L75→L76 (Đúng); L76→L77 (lặp); L76→L78 (thoát vòng lặp); L78→L79 (Đúng) | Pass |
| V2-044-WB-02 | P2 | `test_c2_steps_not_dict_and_json_compat_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_044_CfPFlow_get_config.py` | L68→L70 (Sai); L70→L73 (Sai); L75→L78 (Sai); L78→L80 (Sai) | Pass |
| V2-044-WB-03 | P3 | `test_c2_empty_str_skips_json_loads_returns_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_044_CfPFlow_get_config.py` | L68→L70 (Sai); L70→L71 (Đúng) | Pass |
