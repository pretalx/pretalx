# U082 · `_overlapping_pks` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 239–261)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U082_overlapping_pks.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| entries | P1: rỗng; P2: 1 phần tử; P3: nhiều phần tử |  | số entries: 0, 1, 2, 3 |
| quan hệ thời gian (start_a < end_b and start_b < end_a) | P1: chồng; P2: kề nhau (end_a == start_b); P3: rời |  | start_b = end_a-1s, end_a, end_a+1s |
| subset_pks | P1: None (quét toàn bộ cặp); P2: set chứa pk; P3: set rỗng |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U082-BB-01 | entries: P3; relation: P1; subset: P1 |  | [(1,10,13),(2,11,14),(3,12,15)], subset_pks=None | [1,2,1,3,2,3] (có lặp) | Đúng như kết quả mong đợi | Pass |
| U082-BB-02 | entries: P3; relation: P1; subset: P2 |  | entries 1 chồng 2 và 3: [(1,10,13),(2,11,14),(3,12,15)]; subset={1} | [1] đúng 1 lần (break) | Đúng như kết quả mong đợi | Pass |
| U082-BB-03 | entries: P3; relation: P3; subset: P2 |  | [(1,10,11),(3,12,13)]; subset={3} | [] | Đúng như kết quả mong đợi | Pass |
| U082-BB-04 | entries: P3; relation: P1; subset: P3 |  | entries chồng nhau [(1,10,12),(2,11,13)]; subset=set() | [] | Đúng như kết quả mong đợi | Pass |
| U082-BB-05 | subset: P2 (trùng pk) |  | [(1,10,12),(1,11,13)], subset={1} | [] (pk_b==pk_a bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
