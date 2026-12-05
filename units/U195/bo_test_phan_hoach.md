# U195 · `QuestionsForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 361–389)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U195_QuestionsForm_save.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| tham số submission/speaker/review | P1: truyền vào (ghi đè); P2: None (dùng self.*) | - | không có biên số – chỉ phân hoạch |
| target object tương ứng question.target | P1: có | P2: None (không có target) | không có biên số – chỉ phân hoạch |
| cleaned_data | P1: rỗng; P2: >=1 field | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U195-BB-01 | tham số: P2; target: P1; cleaned_data: P2 | form khởi tạo với submission S1, câu hỏi Q1 target=submission; cleaned_data={'question_Q1':'abc'} | form.save() | save_answer gọi với target_object=S1; Answer(Q1,S1).answer='abc'; field.answer được cập nhật | Đúng như kết quả mong đợi | Pass |
| U195-BB-02 | tham số: P1; target: P1; cleaned_data: P2 | Q1 submission, Q2 speaker; self.submission=S1, self.speaker=SP1 | form.save(speaker=SP2) | Answer Q1 cho S1, Answer Q2 cho SP2 | Đúng như kết quả mong đợi | Pass |
| U195-BB-03 | cleaned_data: P1 | form không có câu hỏi | form.save() | Không lỗi; không tạo Answer | Đúng như kết quả mong đợi | Pass |
| U195-BB-04 | target: P2 | Q2 target=speaker; self.speaker=None | form.save() | Raise ValueError('Cannot save answer to question <pk>: no speaker target object available.') | Đúng như kết quả mong đợi | Pass |
