# U367 · `ReviewTable._raw_score` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 506–507)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U367_ReviewTable__raw_score.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: None -> None; P2: số (int/float/Decimal) -> Decimal làm tròn 1 chữ số | P3: kiểu không định dạng được (str) | quanh mốc làm tròn 2.25: 2.249, 2.25, 2.251; 0; số âm |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U367-BB-01 | value: P1 | - | _raw_score(None) | None | Đúng như kết quả mong đợi | Pass |
| U367-BB-02 | value: P2 | - | _raw_score(-1.04) | Decimal('-1.0') | Đúng như kết quả mong đợi | Pass |
| U367-BB-03 | value: P3 | - | _raw_score('abc') | ValueError (Unknown format code 'f' for str) | Đúng như kết quả mong đợi | Pass |
