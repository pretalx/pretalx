# U101 · `get_line_parts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U101_get_line_parts.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| run1 & (start2 or end2) | P1: True → '├' | - | không có biên số – chỉ phân hoạch |
| run2 & (start1 or end1) | P1: True → '┤' | - | không có biên số – chỉ phân hoạch |
| any(start/end) | P1: có ít nhất 1 start/end → get_separator(end2,start2,start1,end1) | - | số cờ True: 1, 2, 3, 4 |
| run1 or run2 (không start/end) | P1: True → UD '│' | - | không có biên số – chỉ phân hoạch |
| không gì cả | P1: fill_char ('-' hoặc ' ') | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U101-BB-01 | run1 & (start2 or end2): P1 | - | start2=talk, run1=talk, các tham số khác None, fill_char='-' | Trả về ['├'] | Đúng như kết quả mong đợi | Pass |
| U101-BB-02 | run2 & (start1 or end1): P1 | - | end1=talk, run2=talk, các tham số khác None, fill_char='-' | Trả về ['┤'] | Đúng như kết quả mong đợi | Pass |
| U101-BB-03 | any(start/end): P1 | - | start2=talk, start1=talk, run1=run2=None, end1=end2=None, fill_char='-' | Trả về ['┬'] (get_separator(False,True,True,False)) | Đúng như kết quả mong đợi | Pass |
| U101-BB-04 | run1 or run2 (không start/end): P1 | - | run1=talk, các tham số khác None, fill_char='-' | Trả về ['│'] | Đúng như kết quả mong đợi | Pass |
| U101-BB-05 | không gì cả: P1 | - | tất cả None, fill_char=' ' | Trả về [' '] | Đúng như kết quả mong đợi | Pass |
