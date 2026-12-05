# U241 · `MailContext.render_placeholder` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U241_MailContext_render_placeholder.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, placeholder] → identifier trong cache | P1: có (cache hit); P2: chưa có | - | không có biên số – chỉ phân hoạch |
| kết quả placeholder.render | P1: trả giá trị | P2: ném FieldFetchBlocked/DatabaseError (propagate nguyên); P3: ném Exception khác (bọc MailPlaceholderError) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U241-BB-01 | identifier trong cache: P1 | ctx.cache={'name':'X'} | placeholder identifier='name' | Trả 'X'; placeholder.render không được gọi | Đúng như kết quả mong đợi | Pass |
| U241-BB-02 | identifier trong cache: P2; kết quả placeholder.render: P1 | cache rỗng; render trả 'Conf' | placeholder 'event_name' | Trả 'Conf'; ctx.cache['event_name']=='Conf'; render gọi 1 lần với ctx.context_args | Đúng như kết quả mong đợi | Pass |
| U241-BB-03 | identifier trong cache: P2; kết quả placeholder.render: P2 | cache rỗng; render ném DatabaseError('db') | placeholder 'x' | DatabaseError được ném lại nguyên vẹn; cache không có 'x' | Đúng như kết quả mong đợi | Pass |
| U241-BB-04 | identifier trong cache: P2; kết quả placeholder.render: P3 | cache rỗng; render ném ValueError('bad') | placeholder 'x' | MailPlaceholderError "Placeholder 'x' raised ValueError: bad" (__cause__ là ValueError); cache không có 'x' | Đúng như kết quả mong đợi | Pass |
