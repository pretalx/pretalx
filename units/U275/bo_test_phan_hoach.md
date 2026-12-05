# U275 · `get_database_info` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/update_check.py` (dòng 35–46)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U275_get_database_info.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| connection.vendor | P1: chuỗi ('sqlite','postgresql') | P2: ném exception → 'unknown' | không có biên số – chỉ phân hoạch |
| connection.get_database_version() | P1: tuple số | P2: ném exception → version 'unknown' | số phần tử tuple: 1, 2, 3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U275-BB-01 | connection.vendor: P1; connection.get_database_version(): P1 | mock vendor='sqlite', version=(3,40,0) | get_database_info() | Trả về {'type':'sqlite','version':'3.40.0'} | Đúng như kết quả mong đợi | Pass |
| U275-BB-02 | connection.get_database_version(): P2 | vendor='postgresql', get_database_version ném OperationalError | get_database_info() | {'type':'postgresql','version':'unknown'}; logger.debug được gọi | Đúng như kết quả mong đợi | Pass |
| U275-BB-03 | connection.vendor: P2 | truy cập vendor ném Exception | get_database_info() | {'type':'unknown','version':'unknown'} | Đúng như kết quả mong đợi | Pass |
