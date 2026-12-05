# U042 · `CfPEditorMixin._build_field_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 975–1026)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U042_CfPEditorMixin__build_field_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| key in auto_required | P1: True -> visibility 'required'; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, key, fields_config, step, form, auto_required] → visibility (cfp.fields -> default_fields) | P1: 'required'; P2: 'optional'; P3: 'do_not_ask' (+ auto_hidden_reason -> vẫn trả) | P4: 'do_not_ask' không auto_hidden -> None; P5: key không có ở đâu -> 'do_not_ask' | không có biên số – chỉ phân hoạch |
| custom label/help_text | P1: dict i18n -> LazyI18nString; P2: chuỗi có nội dung; P3: rỗng -> dùng get_field_label | - | không có biên số – chỉ phân hoạch |
| form | P1: form có key -> form_field gán label/help; P2: key không có trong form; P3: form None | - | không có biên số – chỉ phân hoạch |
| Input [self, key, fields_config, step, form, auto_required] → field_settings min_length/max_length/max | P1: có giá trị -> truyền qua; P2: thiếu -> None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U042-BB-01 | key in auto_required: P2; visibility (cfp.fields -> default_fields): P1; custom label/help_text: P1; form: P1; field_settings min_length/max_length/max: P1 | cfp.fields={'title':{'visibility':'required','min_length':10,'max_length':200}}; fields_config=[{'key':'title','label':{'en':'My title'},'help_text':{'en':'**Note**'}}]; form có field title, default_values={'title':'x'}; auto_hidden={} | _build_field_data('title', fields_config, step, form, set()) | required True; label là LazyI18nString('My title') và form['title'].label == label; help_text LazyI18nString, form_field.help_text = rich_text('**Note**') (HTML <strong>); min_length 10, max_length 200, max None; default_value 'x'; is_question False; is_auto_required False; auto_hidden_reason None | Đúng như kết quả mong đợi | Pass |
| U042-BB-02 | visibility (cfp.fields -> default_fields): P2; custom label/help_text: P2; form: P2; field_settings min_length/max_length/max: P2 | cfp.fields={'abstract':{'visibility':'optional'}}; fields_config=[{'key':'abstract','label':'Short summary'}]; form không có field 'abstract' | _build_field_data('abstract', fields_config, step, form, set()) | required False; label 'Short summary'; form_field None; min_length/max_length/max None | Đúng như kết quả mong đợi | Pass |
| U042-BB-03 | key in auto_required: P1; custom label/help_text: P3; form: P3 | cfp.fields abstract visibility 'do_not_ask'; fields_config=[{'key':'abstract','label':''}] | _build_field_data('abstract', fields_config, step, None, {'abstract'}) | dict với required True, is_auto_required True; label == get_field_label('abstract', step.label_model); form_field None; default_value None | Đúng như kết quả mong đợi | Pass |
| U042-BB-04 | visibility (cfp.fields -> default_fields): P3 | cfp.fields={'abstract':{'visibility':'do_not_ask'}}; auto_hidden={'abstract':'Hidden by track'} | _build_field_data('abstract', [], step, form, set()) | dict với required None, auto_hidden_reason 'Hidden by track', is_auto_required False | Đúng như kết quả mong đợi | Pass |
| U042-BB-05 | visibility (cfp.fields -> default_fields): P4 | cfp.fields={'abstract':{'visibility':'do_not_ask'}}; auto_hidden={} | _build_field_data('abstract', [], step, form, set()) | None | Đúng như kết quả mong đợi | Pass |
| U042-BB-06 | visibility (cfp.fields -> default_fields): P5 | key 'zzz' không có trong cfp.fields lẫn default_fields; không auto_hidden | _build_field_data('zzz', [], step, form, set()) | None | Đúng như kết quả mong đợi | Pass |
