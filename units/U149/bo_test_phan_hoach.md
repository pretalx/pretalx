# U149 · `CfPFormMixin._update_cfp_texts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/forms.py` (dòng 77–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U149_CfPFormMixin__update_cfp_texts.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| field_name trong self.fields | P1: có | P2: không có → return | không có biên số – chỉ phân hoạch |
| self.field_configuration | P1: dict khác rỗng | P2: None/{} → return | không có biên số – chỉ phân hoạch |
| Input [self, field_name] → field_data.help_text | P1: khác rỗng; P2: rỗng/thiếu | - | không có biên số – chỉ phân hoạch |
| Input [self, field_name] → field_data.label | P1: khác rỗng; P2: thiếu | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U149-BB-01 | field_name trong self.fields: P1; self.field_configuration: P1; field_data.help_text: P1; field_data.label: P1 | config {'title':{'help_text':'Short','label':'Name'}}, field.added_help_text='Max 5 words' | _update_cfp_texts('title') | field.original_help_text=='Short'; help_text == rich_text('Short Max 5 words'); label=='Name' | Đúng như kết quả mong đợi | Pass |
| U149-BB-02 | field_name trong self.fields: P1; self.field_configuration: P1; field_data.help_text: P2; field_data.label: P2 | config {'title':{}} | _update_cfp_texts('title') | original_help_text==''; help_text, label giữ nguyên | Đúng như kết quả mong đợi | Pass |
| U149-BB-03 | field_name trong self.fields: P2 | form không có field 'title'; config khác rỗng | _update_cfp_texts('title') | Không thay đổi gì, không lỗi | Đúng như kết quả mong đợi | Pass |
| U149-BB-04 | self.field_configuration: P2 | form có field 'title'; field_configuration=None | _update_cfp_texts('title') | Không thay đổi label/help_text, không gán original_help_text | Đúng như kết quả mong đợi | Pass |
