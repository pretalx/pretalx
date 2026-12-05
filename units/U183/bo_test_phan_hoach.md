# U183 · `RequestRequire.validate_tag_count` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/forms.py` (dòng 218–225)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U183_RequestRequire_validate_tag_count.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số tag (len(value)) | P1: min<=count<=max | P2: count<min; P3: count>max | min=2,max=4: 1,2,3,4,5; value None → 0 |
| min/max | P1: cả hai; P2: chỉ min; P3: chỉ max; P4: min==max | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U183-BB-01 | số tag (len(value)): P1; min/max: P1 | - | value=[t1,t2,t3], min=2, max=4 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-02 | số tag (len(value)): P1; min/max: P2 | - | value=[t1,t2], min=1, max=None | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-03 | số tag (len(value)): P1; min/max: P3 | - | value=[t1], min=None, max=3 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-04 | số tag (len(value)): P1; min/max: P4 | - | value=[t1,t2], min=2, max=2 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U183-BB-05 | số tag (len(value)): P2; min/max: P4 | - | value=[t1], min=2, max=2 | ValidationError 'Please select exactly 2 tags. You selected 1 tags.' | Đúng như kết quả mong đợi | Pass |
| U183-BB-06 | số tag (len(value)): P2; min/max: P2 | - | value=None, min=1, max=None | ValidationError 'Please select at least 1 tags. You selected 0 tags.' | Đúng như kết quả mong đợi | Pass |
| U183-BB-07 | số tag (len(value)): P3; min/max: P3 | - | value=[t1,t2,t3,t4], min=None, max=3 | ValidationError 'Please select at most 3 tags. You selected 4 tags.' | Đúng như kết quả mong đợi | Pass |
