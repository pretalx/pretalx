# U275 · `get_database_info` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/update_check.py` (dòng 35–46)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U275_get_database_info.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U275-BB-04 | Biên | connection.get_database_version(): tuple 1 phần tử | vendor='postgresql', version=(16,) | get_database_info() | {'type':'postgresql','version':'16'} | Đúng như kết quả mong đợi | Pass |
| U275-BB-05 | Cận biên | connection.get_database_version(): tuple 2 phần tử | vendor='postgresql', version=(16,2) | get_database_info() | {'type':'postgresql','version':'16.2'} | Đúng như kết quả mong đợi | Pass |
| U275-BB-06 | Cận biên | connection.get_database_version(): tuple 3 phần tử | mock vendor='sqlite', version=(3,45,1) | get_database_info() | {'type':'sqlite','version':'3.45.1'} | Đúng như kết quả mong đợi | Pass |
