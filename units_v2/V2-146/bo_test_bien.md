# V2-146 · `CssWidget.get_context` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 197–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_146_CssWidget_get_context.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-146-BB-06 | Biên | `len(subwidgets) = len(widgets_names) = 0` (min, vòng lặp 0 lần) | `attrs={"id": "id_css"}`, `subwidgets=[]`, `widgets_names=[]` | `widget.get_context("css", None, attrs)` | Trả về context với `subwidgets == []`, không lỗi | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-07 | Cận biên | `len(subwidgets) = len(widgets_names) = 1` (min+1, vòng lặp 1 lần) | `attrs={"id": "id_css"}`, `subwidgets=[{"attrs": {}}]`, `widgets_names=["_0"]` | `widget.get_context("css", None, attrs)` | `subwidgets[0]["attrs"]["id"] == "id_css_0"` | Đúng như kết quả mong đợi | Pass |
| V2-146-BB-08 | Cận biên | `len(subwidgets) = len(widgets_names) = 2` (min+2, vòng lặp 2 lần) | `attrs={"id": "id_css"}`, 2 subwidgets, `widgets_names=["", "_text"]` | `widget.get_context("css", None, attrs)` | `id` lần lượt là `"id_css"` và `"id_css_text"` | Đúng như kết quả mong đợi | Pass |
