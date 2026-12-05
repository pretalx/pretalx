# U136 · `QuestionColumnMixin._load_all_answers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 77–105)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U136_QuestionColumnMixin__load_all_answers.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số dòng (record) trong bảng | P1: 0; P2: >=1 | - | 0, 1, nom=3 |
| cột QuestionColumn đang hiển thị | P1: >=1; P2: 0 | - | không có biên số – chỉ phân hoạch |
| answer cho mỗi record | P1: có; P2: không có; P3: nhiều câu hỏi cho 1 record | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U136-BB-01 | số dòng: P2; cột QuestionColumn đang hiển thị: P1; answer cho mỗi record: P1 | 3 submission s1,s2,s3 mỗi bản ghi trả lời q1; cột question_q1 visible | table._load_all_answers() | _answers_cache == {s1.pk:{q1.id:a1}, s2.pk:{q1.id:a2}, s3.pk:{q1.id:a3}} | Đúng như kết quả mong đợi | Pass |
| U136-BB-02 | answer cho mỗi record: P2 | 1 submission s2 không có answer; cột q1 visible | table._load_all_answers() | _answers_cache == {} (không có key s2.pk) | Đúng như kết quả mong đợi | Pass |
| U136-BB-03 | answer cho mỗi record: P3 | 1 submission s1 trả lời q1,q2; cột question_q1, question_q2 visible | table._load_all_answers() | _answers_cache == {s1.pk: {q1.id: a1, q2.id: a2}} | Đúng như kết quả mong đợi | Pass |
| U136-BB-04 | cột QuestionColumn đang hiển thị: P2 | cột question_q1 bị ẩn (không visible) | table._load_all_answers() | cache == {} (không lấy answer của câu hỏi ẩn) | Đúng như kết quả mong đợi | Pass |
