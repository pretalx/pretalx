# V2-243 · `I18nMarkdownTextarea.format_output` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 277–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_243_I18nMarkdownTextarea_format_output.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-243-WB-01 | `START → 1 → 3 → EXIT` | L279→L281 (Sai) |
| P2 | V2-243-WB-02 | `START → 1 → 2 → EXIT` | L279→L280 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-243-WB-01 | P1 | `test_v2_243_c2_branch_false_len_gt_1` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_243_I18nMarkdownTextarea_format_output.py` | L279→L281 (Sai) | Pass |
| V2-243-WB-02 | P2 | `test_v2_243_c2_branch_true_len_le_1` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_243_I18nMarkdownTextarea_format_output.py` | L279→L280 (Đúng) | Pass |
