# U394 · `ResourcesFilter.filter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 392–396)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U394_ResourcesFilter_filter.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: truthy (có resource active); P2: falsy (không có) | - | không có biên số – chỉ phân hoạch |
| resource của submission | P1: có resource active; P2: chỉ resource không active; P3: không có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U394-BB-01 | value: P1; resource: P1 | S1 có link resource active; S2 chỉ có resource không active | value=True | Trả về {S1} | Đúng như kết quả mong đợi | Pass |
| U394-BB-02 | value: P2; resource: P2 | S1 có link resource active; S2 chỉ có resource không active | value=False | Trả về {S2} | Đúng như kết quả mong đợi | Pass |
| U394-BB-03 | value: P2; resource: P3 | S1 có link resource active; S3 không có resource | value=False | Trả về {S3} | Đúng như kết quả mong đợi | Pass |
