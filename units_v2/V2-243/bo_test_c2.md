# V2-243 · `I18nMarkdownTextarea.format_output` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 277–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_243_I18nMarkdownTextarea_format_output.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-243-WB-01 | `START → 1 → 2 → 3 → EXIT` | L279→L280 (Đúng) |
| P2 | V2-243-WB-02 | `START → 1 → 3 → EXIT` | L279→L281 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-243-WB-01 | P1 | `test_v2_243_c2_branch_true_len_le_1` | result = I18nMarkdownTextarea.format_output(SimpleNamespace(), ['<textarea>en</textarea>'… | assert 'i18n-form-single-language' in result; assert result == '<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_1"><texta… | L279→L280 (Đúng) | Pass |
| V2-243-WB-02 | P2 | `test_v2_243_c2_branch_false_len_gt_1` | result = I18nMarkdownTextarea.format_output(SimpleNamespace(), ['<textarea>en</textarea>'… | assert 'i18n-form-single-language' not in result; assert result == '<div class="i18n-form-group i18n-markdown-group" id="id_2"><textarea>en</textarea><textarea… | L279→L281 (Sai) | Pass |
