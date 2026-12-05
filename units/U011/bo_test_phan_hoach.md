# U011 · `TableExportForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 27–105)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U011_TableExportForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| require_name (bool) | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| can_save (bool) | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| is_bound (data truyền vào form) | P1: unbound (data=None); P2: bound | - | không có biên số – chỉ phân hoạch |
| data['save'] (khi bound, có field save) | P1: 'on'/'true' (checked); P2: vắng/'' (unchecked) | - | không có biên số – chỉ phân hoạch |
| instance.serializer | P1: '' / None -> initial 'csv'; P2: 'xlsx'/'json'/'csv' | - | không có biên số – chỉ phân hoạch |
| instance.serializer_options[name] (giá trị đã lưu) | P1: None/không có key; P2: giá trị hợp lệ thuộc choices; P3: field không phải ChoiceField | P4: giá trị không thuộc choices (bị bỏ qua) | không có biên số – chỉ phân hoạch |
| posted serializer (data['serializer']) | P1: trùng serializer.identifier; P2: khác identifier | - | không có biên số – chỉ phân hoạch |
| len(event.locales) | P1: =1 (không có field locale); P2: >=2 (có field <id>_locale) | - | min=1, min+1=2, nom=3 |
| table (bảng live) | P1: None (tự build bảng rỗng); P2: instance PretalxTable | - | không có biên số – chỉ phân hoạch |
| 'filters' in data (bound) | P1: có (đến từ URL danh sách); P2: không | - | không có biên số – chỉ phân hoạch |
| instance.pk | P1: None (mới); P2: có pk (export đã lưu) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U011-BB-01 | require_name: P2; can_save: P1; is_bound: P1; instance.serializer: P1; instance.serializer_options[name]: P1; len(event.locales): P1; table: P1; instance.pk: P1 | event 1 locale (en), user orga, table_class=SubmissionTable, instance=TableExport() mới (pk=None, serializer='', serializer_options=None) | require_name=False, can_save=True, data=None, table=None | 'save' in form.fields (BooleanField required=False); fields['name'].required=True (vì unbound); fields['serializer'].initial='csv'; csv_delimiter.initial=',', csv_list_delimiter.initial='newline', xlsx_list_delimiter.initial='newline'; không có field *_locale; live_table=False; fresh_config=True; filterset != None và filterset.apply_initials=True | Đúng như kết quả mong đợi | Pass |
| U011-BB-02 | require_name: P1; can_save: P1; is_bound: P2; instance.serializer: P2; instance.serializer_options[name]: P2; posted serializer: P1; len(event.locales): P2; table: P2; 'filters' in data: P2; instance.pk: P2 | event.locales=['en','de']; instance đã lưu (pk=1, serializer='xlsx', serializer_options={'delimiter':';'}, filters={'state':['accepted']}); table = bảng SubmissionTable live | require_name=True, can_save=True, table=<table>, data={'serializer':'csv','name':'X'} | 'save' not in form.fields (require_name=True); fields['name'].required=True; fields['serializer'].initial='xlsx'; fields['csv_delimiter'].initial=';'; fields['csv_locale'].required=True (serializer được post trùng 'csv'); live_table=True, form.table is table; from_list_url=False; fresh_config=False; filter_data is form.data; filterset được build (bound) và filterset.apply_initials=False | Đúng như kết quả mong đợi | Pass |
| U011-BB-03 | require_name: P2; can_save: P2; is_bound: P2; posted serializer: P2; len(event.locales): P2; table: P1; 'filters' in data: P1; instance.pk: P1 | event.locales=['en','de'], instance mới | require_name=False, can_save=False, data={'serializer':'xlsx','filters':'?state=submitted'} | 'save' not in form.fields; fields['name'].required=False (bound, không lưu); fields['csv_locale'].required=False và fields['json_locale'].required=False (khác serializer được post); fields['xlsx_locale'].required=True; from_list_url=True; filter_data=QueryDict('state=submitted'); fresh_config=False; filterset.apply_initials=True | Đúng như kết quả mong đợi | Pass |
| U011-BB-04 | require_name: P2; can_save: P1; is_bound: P2; data['save']: P1 | event 1 locale, instance mới, table=None | require_name=False, can_save=True, data={'serializer':'csv','save':'on'} | fields['name'].required=True (saving=True) | Đúng như kết quả mong đợi | Pass |
| U011-BB-05 | require_name: P2; can_save: P1; is_bound: P2; data['save']: P2 | event 1 locale, instance mới, table=None | require_name=False, can_save=True, data={'serializer':'csv','name':''} | fields['name'].required=False (bound, không lưu); from_list_url=False; filter_data is form.data | Đúng như kết quả mong đợi | Pass |
| U011-BB-06 | instance.serializer_options[name]: P3 | Có serializer plugin (identifier 'txt') với option_fields={'prefix': forms.CharField(required=False)}; instance.serializer_options={'prefix':'abc'} | unbound (data=None), require_name=False, can_save=False | fields['txt_prefix'].initial='abc' (field không phải ChoiceField nên giá trị đã lưu được dùng trực tiếp) | Đúng như kết quả mong đợi | Pass |
| U011-BB-07 | instance.serializer_options[name]: P4 | instance.serializer_options={'delimiter':'¦'}; các biến khác hợp lệ (event 1 locale, instance mới) | unbound (data=None) | fields['csv_delimiter'].initial=',' (giá trị lưu không hợp lệ bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
