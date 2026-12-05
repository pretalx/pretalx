# U033 · `PretalxTable._apply_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 435–501)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U033_PretalxTable__apply_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ordering | P1: rỗng/None; P2: list | - | không có biên số – chỉ phân hoạch |
| loại cột | P1: FunctionOrderMixin có lookup; P2: có apply_custom_ordering (QuestionColumn); P3: có bound_column.order_by accessor; P4: không accessor nhưng là model field | P5: không có trong self.columns; P6: không thuộc loại nào | không có biên số – chỉ phân hoạch |
| hướng | P1: tăng; P2: giảm ('-') | - | không có biên số – chỉ phân hoạch |
| accessor đã có dấu '-' | P1: không; P2: có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U033-BB-01 | ordering: P1 | - | ordering=[] | trả queryset gốc (không gọi order_by) | Đúng như kết quả mong đợi | Pass |
| U033-BB-02 | ordering: P2; loại cột: P1; hướng: P1 | cột title order_by={'title': Lower('title')} | ['title'] | queryset annotate _sort_title=Lower('title'); query.order_by == ('_sort_title','pk') | Đúng như kết quả mong đợi | Pass |
| U033-BB-03 | loại cột: P2; hướng: P2 | cột question_4 (QuestionColumn) | ['-question_4'] | annotate _question_4_answer; order_by ('-_question_4_answer','pk') | Đúng như kết quả mong đợi | Pass |
| U033-BB-04 | loại cột: P3; accessor đã có dấu '-': P1; hướng: P2 | cột speaker order_by=('speakers__name',) (Submission không có trường speaker) | ['-speaker'] | order_by ('-speakers__name','pk') | Đúng như kết quả mong đợi | Pass |
| U033-BB-05 | loại cột: P3; accessor đã có dấu '-': P2; hướng: P1 | cột order_by=('-created',) | ['col'] | order_by ('created','pk') | Đúng như kết quả mong đợi | Pass |
| U033-BB-06 | loại cột: P4 | cột 'state' có order_by rỗng, Meta.model có field state | ['-state'] | order_by ('-state','pk') | Đúng như kết quả mong đợi | Pass |
| U033-BB-07 | loại cột: P5 | - | ['unknown'] | trả queryset gốc, không thêm 'pk' | Đúng như kết quả mong đợi | Pass |
| U033-BB-08 | loại cột: P6 | cột không accessor, không model field | ['x'] | queryset gốc | Đúng như kết quả mong đợi | Pass |
