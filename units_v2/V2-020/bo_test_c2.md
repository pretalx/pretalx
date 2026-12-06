# V2-020 · `FormLoggingMixin.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 134–168)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_020_FormLoggingMixin_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-020-WB-01 | `START → 1 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 16 → 17 → EXIT` | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) |
| P2 | V2-020-WB-02 | `START → 1 → 5 → 6 → 8 → 9 → 10 → 11 → 12 → 13 → 15 → 16 → 18 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) |
| P3 | V2-020-WB-03 | `START → 1 → 2 → 3 → EXIT` | L137→L138 (Đúng); L138→L139 (Đúng) |
| P4 | V2-020-WB-04 | `START → 1 → 5 → 6 → 8 → 9 → 11 → 19 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) |
| P5 | V2-020-WB-05 | `START → 1 → 2 → 4 → EXIT` | L137→L138 (Đúng); L138→L140 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-020-WB-01 | P1 | `test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_020_FormLoggingMixin_form_valid.py` | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) | Pass |
| V2-020-WB-02 | P2 | `test_form_logging_mixin_form_valid_logs_without_instance_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_020_FormLoggingMixin_form_valid.py` | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) | Pass |
| V2-020-WB-03 | P3 | `test_form_logging_mixin_form_valid_skip_logging_with_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_020_FormLoggingMixin_form_valid.py` | L137→L138 (Đúng); L138→L139 (Đúng) | Pass |
| V2-020-WB-04 | P4 | `test_form_logging_mixin_form_valid_without_super_without_message_and_no_log` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_020_FormLoggingMixin_form_valid.py` | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) | Pass |
| V2-020-WB-05 | P5 | `test_form_logging_mixin_form_valid_skip_logging_without_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_020_FormLoggingMixin_form_valid.py` | L137→L138 (Đúng); L138→L140 (Sai) | Pass |
