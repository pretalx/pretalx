# U333 · `QuestionColumn.apply_custom_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 497–507)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U333_QuestionColumn_apply_custom_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| question.target | P1: 'submission'; P2: 'speaker'; P3: 'reviewer' | - | không có biên số – chỉ phân hoạch |
| is_descending | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U333-BB-01 | question.target: P1; is_descending: P1 | question id=4 target submission; queryset Submission | is_descending=False | queryset có annotation '_question_4_answer' (Subquery lọc Answer submission_id=OuterRef('pk'), question_id=4); order_keys=['_question_4_answer'] | Đúng như kết quả mong đợi | Pass |
| U333-BB-02 | question.target: P2; is_descending: P2 | question id=4 target speaker; queryset User | is_descending=True | subquery lọc Answer speaker_id=OuterRef('pk'), question_id=4; order_keys=['-_question_4_answer'] | Đúng như kết quả mong đợi | Pass |
| U333-BB-03 | question.target: P3 | question target reviewer | False | subquery lọc theo review_id | Đúng như kết quả mong đợi | Pass |
