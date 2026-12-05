# U142 · `get_used_placeholders` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 372–384)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U142_get_used_placeholders.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| text | P1: falsy (None, '', {}); P2: str; P3: đối tượng có .data (LazyI18nString); P4: dict ngôn ngữ→str; P5: kiểu khác (int) | P6: str có dấu ngoặc không cân ('{abc') | không có biên số – chỉ phân hoạch |
| số placeholder trong str | P1: 0; P2: 1; P3: nhiều/trùng; P4: '{}' rỗng (bỏ qua) | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U142-BB-01 | text: P1 | - | None | set() | Đúng như kết quả mong đợi | Pass |
| U142-BB-02 | text: P2; số placeholder trong str: P2 | - | 'Hi {name}' | {'name'} | Đúng như kết quả mong đợi | Pass |
| U142-BB-03 | text: P3; số placeholder trong str: P4 | LazyI18nString với data={'en':'Hello {}'} | text=lazy | set() ('{}' rỗng bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U142-BB-04 | text: P4; số placeholder trong str: P3 | - | {'en':'{x} {y} {x}','de':None} | {'x','y'} | Đúng như kết quả mong đợi | Pass |
| U142-BB-05 | text: P5 | - | 42 | set() | Đúng như kết quả mong đợi | Pass |
| U142-BB-06 | text: P2; số placeholder trong str: P1 | - | 'Hello' | set() | Đúng như kết quả mong đợi | Pass |
| U142-BB-07 | text: P6 | - | 'Hi {name' | Mong đợi set() hoặc lỗi validation thân thiện; thực tế string.Formatter().parse ném ValueError "expected '}' before end of string" [NGHI LỖI: chuỗi template lỗi cú pháp gây ValueError không được xử lý] | XFAIL (NGHI LỖI: chuỗi template lỗi cú pháp gây ValueError không được xử lý) | XFAIL |
