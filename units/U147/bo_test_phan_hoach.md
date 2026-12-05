# U147 · `get_option_count_help_text` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U147_get_option_count_help_text.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| min_number | P1: None/0; P2: >=1 | - | 0, 1, 2 |
| max_number | P1: None/0; P2: >=1 | - | max so với min: min-1, =min, min+1 |
| text | P1: rỗng/None; P2: có nội dung | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U147-BB-01 | min_number: P1; max_number: P1; text: P2 | - | text='Pick', min=None, max=None | 'Pick' (giữ nguyên) | Đúng như kết quả mong đợi | Pass |
| U147-BB-02 | min_number: P2; max_number: P2; text: P2 | - | text='Pick', min=2, max=4 | 'Pick Please select between 2 and 4 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-03 | min_number: P2; max_number: P1; text: P1 | - | text=None, min=1, max=None | 'Please select at least 1 options.' | Đúng như kết quả mong đợi | Pass |
| U147-BB-04 | min_number: P1; max_number: P2; text: P1 | - | text='', min=0, max=4 | 'Please select at most 4 options.' | Đúng như kết quả mong đợi | Pass |
