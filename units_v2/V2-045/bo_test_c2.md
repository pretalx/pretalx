# U129 · `CfPFlow.update_field_config` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 149–168)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U129-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) |
| P2 | U129-WB-02 | `START → 1 → 6 → 7 → 8 → 9 → EXIT` | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) |
| P3 | U129-WB-03 | `START → 1 → 2 → 4 → 11 → EXIT` | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) |
| P4 | U129-WB-04 | `START → 1 → 6 → 8 → 10 → EXIT` | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U129-WB-01 | P1 | initial_fields=[{'key': 'other', 'label': 'Other'}, {'key': 'title', 'label': 'Old'}]; label='New Title'; help_text='New Help' | expected_field={'key': 'title', 'label': 'New Title', 'help_text': 'New Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) | Pass |
| U129-WB-02 | P2 | initial_fields=[]; label='Created Label'; help_text='Created Help' | expected_field={'key': 'title', 'label': 'Created Label', 'help_text': 'Created Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) | Pass |
| U129-WB-03 | P3 | initial_fields=[{'key': 'title', 'label': 'Old', 'help_text': 'Old Help'}]; label=None; help_text=None | expected_field={'key': 'title', 'label': 'Old', 'help_text': 'Old Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) | Pass |
| U129-WB-04 | P4 | initial_fields=[]; label=None; help_text=None | expected_field={'key': 'title'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) | Pass |
