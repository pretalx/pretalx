# U101 · `get_line_parts` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 111–124)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U101_get_line_parts.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U101-BB-06 | Biên | any(start/end): P1 (biên số cờ True=1) | - | start1=talk, các khác None | Trả về ['┐'] (get_separator(False,False,True,False)) | Đúng như kết quả mong đợi | Pass |
| U101-BB-07 | Biên | any(start/end): P1 (biên số cờ True=4) | - | end2=start2=start1=end1=talk, run1=run2=None | Trả về ['┼'] (tổng cờ >=3) | Đúng như kết quả mong đợi | Pass |
| U101-BB-08 | Cận biên | any(start/end): P1 (cận biên số cờ True=2) | - | end2=talk, end1=talk, các khác None | Trả về ['┴'] | Đúng như kết quả mong đợi | Pass |
| U101-BB-09 | Cận biên | any(start/end): P1 (cận biên số cờ True=3) | - | end2=start2=start1=talk, end1=None, run1=run2=None | Trả về ['┼'] | Đúng như kết quả mong đợi | Pass |
