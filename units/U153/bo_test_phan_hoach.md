# U153 · `TemplateColumn.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 174–216)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U153_TemplateColumn_render.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table.context | P1: Context; P2: dict thường; P3: None/không có | - | không có biên số – chỉ phân hoạch |
| template_context | P1: {} ; P2: giá trị tĩnh; P3: callable(record, table) | - | không có biên số – chỉ phân hoạch |
| context_object_name | P1: mặc định 'record'; P2: tên tuỳ chỉnh | - | không có biên số – chỉ phân hoạch |
| nguồn template | P1: template_code; P2: template_name | - | không có biên số – chỉ phân hoạch |
| kết quả render | P1: có nội dung; P2: rỗng/chỉ khoảng trắng | - | không có biên số – chỉ phân hoạch |
| kwargs['bound_row'] | P1: có | P2: thiếu | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U153-BB-01 | table.context: P3; template_context: P1; context_object_name: P1; nguồn template: P1; kết quả render: P1; kwargs['bound_row']: P1 | TemplateColumn(template_code='{{ record.title }}'), table không có context | record.title='Talk' | trả 'Talk' | Đúng như kết quả mong đợi | Pass |
| U153-BB-02 | table.context: P1; template_context: P2; context_object_name: P2 | table.context=Context({'request':req}, autoescape=False); template_context={'a':'X'}; context_object_name='sub'; template_code='{{ a }}:{{ sub.title }}' | record.title='<b>', bound_row có row_counter | 'X:&lt;b&gt;' (luôn escape); sau đó context.autoescape được trả về False | Đúng như kết quả mong đợi | Pass |
| U153-BB-03 | table.context: P2; template_context: P3 | table.context={'x':1}; template_context={'b': lambda r,t: r.pk}; template_code='{{ x }}-{{ b }}' | record.pk=7, bound_row có row_counter | '1-7'; dict gốc có thêm key 'table' | Đúng như kết quả mong đợi | Pass |
| U153-BB-04 | nguồn template: P2 | template_name='common/question_answer.html' (dùng _cached_template) | column.render(record, table, value, bound_column, bound_row=row) | nội dung template render bằng context hiện có | Đúng như kết quả mong đợi | Pass |
| U153-BB-05 | kết quả render: P2 | template_code='   ' | column.render(record, table, value, bound_column, bound_row=row) | trả placeholder '&mdash;' | Đúng như kết quả mong đợi | Pass |
| U153-BB-06 | kwargs['bound_row']: P2 | - | gọi render không truyền bound_row | KeyError 'bound_row' | Đúng như kết quả mong đợi | Pass |
