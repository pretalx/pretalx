# U155 · `ChoiceFilter._grouped_choices` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 311–321)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U155_ChoiceFilter__grouped_choices.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.choices | P1: rỗng; P2: không có group; P3: group liên tiếp giống nhau; P4: group xen kẽ | - | số choice: 0, 1, 2 |
| choice.group | P1: ''/None; P2: chuỗi/lazy string | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U155-BB-01 | self.choices: P2; choice.group: P1 | - | ChoiceFilter(choices=[('a','A'),('b','B')]) | [('a','A'),('b','B')] | Đúng như kết quả mong đợi | Pass |
| U155-BB-02 | self.choices: P3; choice.group: P2 | choices=[FilterChoice('a','A',group='G'), FilterChoice('b','B',group='G')] | table_filter._grouped_choices() | [('G', [('a','A'),('b','B')])] | Đúng như kết quả mong đợi | Pass |
| U155-BB-03 | self.choices: P4 | group G, H, G | table_filter._grouped_choices() | kỳ vọng gom về 1 nhóm G; thực tế [('G',[a]),('H',[b]),('G',[c])] [NGHI LỖI: nhóm trùng tên khi choices không sắp theo group] | XFAIL (NGHI LỖI: nhóm trùng tên khi choices không sắp theo group) | XFAIL |
