# U007 · `form_media` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/form_media.py` (dòng 33–93)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U007_form_media.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U007-BB-09 | Biên | phần tử trong context: kích thước list 0 (P7) | context {'forms': []} | form_media(context) | Media rỗng | Đúng như kết quả mong đợi | Pass |
| U007-BB-10 | Biên | extra_js / extra_css: số mục 0 (extra_js '') | Context({}) | form_media(context, extra_js='') | Không thêm Script nào | Đúng như kết quả mong đợi | Pass |
| U007-BB-11 | Cận biên | phần tử trong context: kích thước list 1 (P6) | context {'forms': [FormA(js 'a.js')]} | form_media(context) | Media chứa DEFAULT_FORM_MEDIA và 'a.js' | Đúng như kết quả mong đợi | Pass |
| U007-BB-12 | Cận biên | extra_js / extra_css: số mục 1 (extra_css) | Context({}) | form_media(context, extra_css='x.css') | Media._css=={'all':['x.css']} | Đúng như kết quả mong đợi | Pass |
| U007-BB-13 | Cận biên | extra_js / extra_css: số mục 2 (extra_js) | Context({}) | form_media(context, extra_js='a.js,b.js') | Media có 2 Script 'a.js','b.js' với thuộc tính defer | Đúng như kết quả mong đợi | Pass |
