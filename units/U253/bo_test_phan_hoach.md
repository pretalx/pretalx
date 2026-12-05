# U253 · `Availability.union` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/availability.py` (dòng 144–161)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U253_Availability_union.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| availabilities | P1: rỗng; P2: 1 phần tử; P3: nhiều, rời nhau; P4: chồng; P5: kề nhau (gộp vì non-strict); P6: lồng nhau; P7: chưa sắp xếp / generator |  | số phần tử: 0, 1, 2; khoảng cách: -1s, 0, +1s |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U253-BB-01 | availabilities: P3 |  | Availability.union([10-11, 12-13]) | 2 phần tử 10-11, 12-13 | Đúng như kết quả mong đợi | Pass |
| U253-BB-02 | availabilities: P6 |  | union([10-14, 11-12]) | [10:00-14:00] | Đúng như kết quả mong đợi | Pass |
| U253-BB-03 | availabilities: P7 |  | union(generator (12-13, 10-11, 10:30-12:30)) | [10:00-13:00] (sắp theo start rồi gộp) | Đúng như kết quả mong đợi | Pass |
