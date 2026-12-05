# U074 · `XLSXSerializer.format_value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 226–247)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U074_XLSXSerializer_format_value.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (kiểu) | P1: list/tuple/set; P2: datetime aware; P3: date/datetime năm >=1900; P4: None/bool/int/float/Decimal/time; P5: khác (str, LazyI18nString) | P6: date/datetime năm <1900 (Excel không hiển thị) | năm: 1899, 1900, 1901 |
| phần tử trong list | P1: bool -> Yes/No; P2: None -> ''; P3: giá trị khác | - | không có biên số – chỉ phân hoạch |
| list_delimiter | P1: newline; P2: comma; P3: không hợp lệ | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U074-BB-01 | value: P1; phần tử trong list: P1; list_delimiter: P1 | XLSXSerializer, list_delimiter='newline' | [True, False] | 'Yes\nNo' | Đúng như kết quả mong đợi | Pass |
| U074-BB-02 | value: P1; phần tử trong list: P2; list_delimiter: P2 | list_delimiter='comma' | [None, None] | ', ' (mỗi None thành '') | Đúng như kết quả mong đợi | Pass |
| U074-BB-03 | value: P1; phần tử trong list: P3; list_delimiter: P3 | list_delimiter=None | ['a','b'] | 'a\nb' | Đúng như kết quả mong đợi | Pass |
| U074-BB-04 | value: P2 | timezone.override('Europe/Berlin') | datetime(2024,1,1,12,tzinfo=UTC) | datetime 2024-01-01 13:00+01:00 (localtime) | Đúng như kết quả mong đợi | Pass |
| U074-BB-05 | value: P3 | - | date(2024,1,2) | date(2024,1,2) (giữ nguyên kiểu date) | Đúng như kết quả mong đợi | Pass |
| U074-BB-06 | value: P4 | - | None / True / 5 / 1.5 / Decimal('2') / time(8,0) | trả lại đúng giá trị/kiểu đầu vào | Đúng như kết quả mong đợi | Pass |
| U074-BB-07 | value: P5 | - | 'abc' / LazyI18nString({'en':'X'}) | 'abc' / 'X' | Đúng như kết quả mong đợi | Pass |
| U074-BB-08 | value: P6 | - | datetime(1800,1,1,10,0) | '1800-01-01T10:00:00' | Đúng như kết quả mong đợi | Pass |
