# U007 · `form_media` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/form_media.py` (dòng 33–93)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U007_form_media.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context['__form_media_only_once'] | P1: chưa có → xử lý và đặt True | P2: True → trả '' | không có biên số – chỉ phân hoạch |
| phần tử trong context | P1: BaseFormSet có form; P2: BaseFormSet rỗng → empty_form.media; P3: BaseForm; P4: forms.Media; P5: list/set form tên 'extra_forms' → mọi form; P6: list/set form tên khác → chỉ form đầu; P7: list rỗng/không phải form → bỏ | - | kích thước list: 0, 1, 2 |
| always_base | P1: False; P2: True → luôn thêm DEFAULT_FORM_MEDIA | - | không có biên số – chỉ phân hoạch |
| table_media + table/filterset | P1: False → bỏ; P2: True có filterset → FILTER_MEDIA; P3: True có table (configuration_form, exportable) | - | không có biên số – chỉ phân hoạch |
| extra_js / extra_css | P1: None/''; P2: chuỗi phân tách ',' | - | số mục: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U007-BB-01 | context['__form_media_only_once']: P1; phần tử trong context: P3; always_base: P1; table_media + table/filterset: P1; extra_js / extra_css: P1 | context {'form': Form có Media js=['a.js']} | form_media(context) | Media chứa DEFAULT_FORM_MEDIA (đứng trước) và 'a.js'; context['__form_media_only_once']==True | Đúng như kết quả mong đợi | Pass |
| U007-BB-02 | context['__form_media_only_once']: P1; phần tử trong context: P1; always_base: P2; table_media + table/filterset: P2; extra_js / extra_css: P2 | context {'formset': FormSet 1 form (form media 'f.js'), 'filterset': fs} | form_media(context, always_base=True, table_media=True, extra_js='x.js') | Media chứa DEFAULT_FORM_MEDIA, DEFAULT_FORMSET_MEDIA, 'f.js', FILTER_MEDIA và Script 'x.js' (defer); không có DEFAULT_TABLE_MEDIA (không có table) | Đúng như kết quả mong đợi | Pass |
| U007-BB-03 | context['__form_media_only_once']: P1; phần tử trong context: P2; always_base: P1; table_media + table/filterset: P1; extra_js / extra_css: P1 | FormSet 0 form, empty_form media 'e.js' | form_media(context) | Media chứa DEFAULT_FORMSET_MEDIA và 'e.js' | Đúng như kết quả mong đợi | Pass |
| U007-BB-04 | context['__form_media_only_once']: P1; phần tử trong context: P4; always_base: P1; table_media + table/filterset: P1; extra_js / extra_css: P1 | context {'media': forms.Media(js=['m.js'])} | form_media(context) | Media chứa 'm.js' và DEFAULT_FORM_MEDIA | Đúng như kết quả mong đợi | Pass |
| U007-BB-05 | context['__form_media_only_once']: P1; phần tử trong context: P5; always_base: P1; table_media + table/filterset: P1; extra_js / extra_css: P1 | context {'extra_forms': [FormA(js 'a.js'), FormB(js 'b.js')]} | form_media(context) | Media chứa cả 'a.js' và 'b.js' | Đúng như kết quả mong đợi | Pass |
| U007-BB-06 | context['__form_media_only_once']: P1; phần tử trong context: P6; always_base: P1; table_media + table/filterset: P1; extra_js / extra_css: P1 | context {'forms': [FormA(js 'a.js'), FormB(js 'b.js')]} | form_media(context) | Media chứa 'a.js', không chứa 'b.js' | Đúng như kết quả mong đợi | Pass |
| U007-BB-07 | context['__form_media_only_once']: P1; phần tử trong context: P7; always_base: P1; table_media + table/filterset: P3; extra_js / extra_css: P1 | context {'names': ['a','b'], 'table': table có filterset, configuration_form (media 'c.js'), exportable=True} | form_media(context, table_media=True) | list không phải form bị bỏ; Media chứa FILTER_MEDIA, DEFAULT_TABLE_MEDIA, 'c.js', media export_form và columns_form | Đúng như kết quả mong đợi | Pass |
| U007-BB-08 | context['__form_media_only_once']: P2 | context={'__form_media_only_once': True} | form_media(context) | Trả về '' | Đúng như kết quả mong đợi | Pass |
