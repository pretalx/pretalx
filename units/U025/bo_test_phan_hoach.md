# U025 · `missing_questions_for_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 137–182)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U025_missing_questions_for_speaker.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [speaker, submissions, questions] → speaker_submissions (submissions có speaker) | P1: rỗng; P2: >=1 submission | - | số phần tử: 0, 1, 2 |
| questions theo target | P1: chỉ SUBMISSION; P2: chỉ SPEAKER; P3: REVIEWER (bị bỏ qua); P4: rỗng | - | số câu hỏi: 0, 1, nhiều |
| phạm vi câu hỏi (tracks/submission_types) | P1: không giới hạn; P2: giới hạn khớp submission; P3: giới hạn không khớp | - | không có biên số – chỉ phân hoạch |
| Answer tương ứng | P1: có và is_answered; P2: có nhưng rỗng (answer_string=='') | P3: không có answer | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U025-BB-01 | speaker_submissions: P2; questions: P1; phạm vi: P1; Answer: P1 | speaker có 1 submission S1; Q_sub target=submission không giới hạn; S1 có Answer cho Q_sub answer='abc' | questions=[Q_sub] | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U025-BB-02 | speaker_submissions: P2; questions: P2; phạm vi: P2; Answer: P2 | speaker có S1 type ST1; Q_sp target=speaker giới hạn submission_types={ST1}; Answer speaker cho Q_sp answer='' (answer_string rỗng) | questions=[Q_sp] | Trả về [Q_sp] (answer rỗng -> is_answered=False) | Đúng như kết quả mong đợi | Pass |
| U025-BB-03 | speaker_submissions: P1; questions: P3 | speaker không có submission; Q_rev target=reviewer | questions=[Q_rev] | Trả về [] (câu hỏi reviewer bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U025-BB-04 | speaker_submissions: P2; questions: P4 | speaker có 1 submission S1 | questions=[] | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U025-BB-05 | speaker_submissions: P2; questions: P1; phạm vi: P3 | Q_sub target=submission giới hạn track T2; S1 thuộc track T1; không có Answer | questions=[Q_sub] | Trả về [] (câu hỏi không áp dụng cho S1) | Đúng như kết quả mong đợi | Pass |
| U025-BB-06 | speaker_submissions: P2; questions: P1; phạm vi: P1; Answer: P3 | speaker có S1; Q_sub không giới hạn; không có Answer nào | questions=[Q_sub] | Trả về [Q_sub] | Đúng như kết quả mong đợi | Pass |
