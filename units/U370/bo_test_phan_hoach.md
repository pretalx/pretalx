# U370 · `QuestionView.target_tables` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 250–251)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U370_QuestionView_target_tables.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| list_target_slugs | P1: ('sessions','speakers') -> 1 bảng mỗi slug | - | không có biên số – chỉ phân hoạch |
| câu hỏi của event theo target | P1: có câu hỏi; P2: không có câu hỏi target đó | - | số câu hỏi/target: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U370-BB-01 | list_target_slugs: P1; câu hỏi của event theo target: P1 | event có Q1 target submission, Q2 target speaker, Q3 target reviewer | view.target_tables | dict khóa đúng ['sessions','speakers']; bảng 'sessions' chỉ chứa Q1, 'speakers' chỉ chứa Q2; Q3 không xuất hiện | Đúng như kết quả mong đợi | Pass |
| U370-BB-02 | câu hỏi của event theo target: P2 | event không có câu hỏi nào | view.target_tables | Vẫn có 2 khóa 'sessions','speakers'; mỗi bảng 0 dòng | Đúng như kết quả mong đợi | Pass |
