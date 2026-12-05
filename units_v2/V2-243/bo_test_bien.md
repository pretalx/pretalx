# V2-243 · `I18nMarkdownTextarea.format_output` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 277–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_243_I18nMarkdownTextarea_format_output.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-243-BB-05 | Biên | `len(rendered_widgets) = 0` (min, P1) | Khởi tạo đối tượng `self` giả | `format_output([], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-06 | Biên | `len(rendered_widgets) = 1` (ngưỡng `<= 1`, max P1) | Khởi tạo đối tượng `self` giả | `format_output(["<w1/>"], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="id_a"><w1/></div>'` | Đúng như kết quả mong đợi | Pass |
| V2-243-BB-07 | Cận biên | `len(rendered_widgets) = 2` (ngưỡng `1 + 1`, min P2) | Khởi tạo đối tượng `self` giả | `format_output(["<w1/>", "<w2/>"], "id_a")` | `'<div class="i18n-form-group i18n-markdown-group" id="id_a"><w1/><w2/></div>'` | Đúng như kết quả mong đợi | Pass |
