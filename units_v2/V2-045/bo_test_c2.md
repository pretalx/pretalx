# V2-045 · `CfPFlow.update_field_config` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 149–168)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_045_CfPFlow_update_field_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-045-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 11 → EXIT` | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) |
| P2 | V2-045-WB-02 | `START → 1 → 2 → 4 → 11 → EXIT` | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) |
| P3 | V2-045-WB-03 | `START → 1 → 2 → 4 → 11 → EXIT ; START → 1 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) |
| P4 | V2-045-WB-04 | `START → 1 → 2 → 4 → 11 → EXIT ; START → 1 → 6 → 8 → 10 → 11 → EXIT` | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-045-WB-01 | P1 | `test_cfp_flow_update_field_config_branches[initial_fields0-New Title-New Help-expected_field0]` | Tham số (initial_fields, label, help_text, expected_field) = ([{'key': 'other', 'label': 'Other'}, {'key': 'title', 'label': 'Old'}], 'New Title', 'New Help', {'key': 'title', 'label': 'New Title', 'help_text': 'New Hel… | assert len(saved) == 1; assert saved[0]['steps']['info']['fields'][-1] == expected_field | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) | Pass |
| V2-045-WB-02 | P2 | `test_cfp_flow_update_field_config_branches[initial_fields1-None-None-expected_field1]` | Tham số (initial_fields, label, help_text, expected_field) = ([{'key': 'title', 'label': 'Old', 'help_text': 'Old Help'}], None, None, {'key': 'title', 'label': 'Old', 'help_text': 'Old Help'}); cfp_flow = CfPFlow(_make… | assert len(saved) == 1; assert saved[0]['steps']['info']['fields'][-1] == expected_field | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) | Pass |
| V2-045-WB-03 | P3 | `test_cfp_flow_update_field_config_branches[initial_fields2-Created Label-Created Help-expected_field2]` | Tham số (initial_fields, label, help_text, expected_field) = ([], 'Created Label', 'Created Help', {'key': 'title', 'label': 'Created Label', 'help_text': 'Created Help'}); cfp_flow = CfPFlow(_make_event()); cfp_flow.co… | assert len(saved) == 1; assert saved[0]['steps']['info']['fields'][-1] == expected_field | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) | Pass |
| V2-045-WB-04 | P4 | `test_cfp_flow_update_field_config_branches[initial_fields3-None-None-expected_field3]` | Tham số (initial_fields, label, help_text, expected_field) = ([], None, None, {'key': 'title'}); cfp_flow = CfPFlow(_make_event()); cfp_flow.config = {'steps': {'info': {'fields': initial_fields}}}; saved = [] (+1 thiết… | assert len(saved) == 1; assert saved[0]['steps']['info']['fields'][-1] == expected_field | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) | Pass |
