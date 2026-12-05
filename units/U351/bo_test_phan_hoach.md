# U351 · `TrustedPlainMailTextPlaceholder.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 165–166)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U351_TrustedPlainMailTextPlaceholder_render.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context | P1: chứa đủ các key trong self._args | P2: thiếu key → KeyError | không có biên số – chỉ phân hoạch |
| _args | P1: rỗng; P2: ≥1 tham số | - | số args: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U351-BB-01 | context: P1; _args: P2 | ph=TrustedPlainMailTextPlaceholder('name',['event'], func=lambda event: event.name) | render({'event':E(name='Conf'),'user':u}) | 'Conf' (chỉ truyền khoá 'event' cho func) | Đúng như kết quả mong đợi | Pass |
| U351-BB-02 | context: P1; _args: P1 | ph với args=[], func=lambda: 'x' | render({'event':E}) | 'x' (func gọi không tham số) | Đúng như kết quả mong đợi | Pass |
| U351-BB-03 | context: P2; _args: P2 | ph args=['event'] | render({}) | KeyError 'event' | Đúng như kết quả mong đợi | Pass |
