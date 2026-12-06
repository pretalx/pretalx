# V2-045 · `CfPFlow.update_field_config` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 149–168)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_045_CfPFlow_update_field_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-045-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) |
| P2 | V2-045-WB-02 | `START → 1 → 6 → 7 → 8 → 9 → 10 → EXIT` | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) |
| P3 | V2-045-WB-03 | `START → 1 → 2 → 4 → 12 → EXIT` | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) |
| P4 | V2-045-WB-04 | `START → 1 → 6 → 7 → 9 → 11 → EXIT` | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-045-WB-01 | P1 | `test_cfp_flow_update_field_config_branches[initial_fields0-New Title-New Help-expected_field0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_045_CfPFlow_update_field_config.py` | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) | Pass |
| V2-045-WB-02 | P2 | `test_cfp_flow_update_field_config_branches[initial_fields2-Created Label-Created Help-expected_field2]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_045_CfPFlow_update_field_config.py` | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) | Pass |
| V2-045-WB-03 | P3 | `test_cfp_flow_update_field_config_branches[initial_fields1-None-None-expected_field1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_045_CfPFlow_update_field_config.py` | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) | Pass |
| V2-045-WB-04 | P4 | `test_cfp_flow_update_field_config_branches[initial_fields3-None-None-expected_field3]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_045_CfPFlow_update_field_config.py` | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) | Pass |
