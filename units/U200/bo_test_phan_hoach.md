# U200 · `validate_option_count` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 31–38)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U200_validate_option_count.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (số phần tử khác nhau) | P1: count trong [min,max] | P2: count < min; P3: count > max | min=2,max=4: count 1,2,3,4,5 |
| min_number / max_number | P1: None/0 (không giới hạn); P2: >=1 | - | không có biên số – chỉ phân hoạch |
| value rỗng/None | P1: None/[] -> count=0 | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U200-BB-01 | value (count): P1; min_number / max_number: P2 | - | value=['a','b','c'], min=2, max=4 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U200-BB-02 | value (count): P1; min_number / max_number: P1; value rỗng: P1 | - | value=None, min=None, max=None | Không lỗi (count=0, không giới hạn) | Đúng như kết quả mong đợi | Pass |
| U200-BB-03 | value (count): P2 | - | value=['a','a','a'], min=2, max=None | count=1 -> ValidationError 'Please select at least 2 options. You selected 1 options.' | Đúng như kết quả mong đợi | Pass |
| U200-BB-04 | value (count): P3 | - | value=['a','b','c'], min=None, max=2 | ValidationError 'Please select at most 2 options. You selected 3 options.' | Đúng như kết quả mong đợi | Pass |
