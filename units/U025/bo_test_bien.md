# U025 · `missing_questions_for_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 137–182)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U025_missing_questions_for_speaker.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U025-BB-07 | Biên | speaker_submissions: 0 (P1) | speaker không có submission; Q_sub target=submission; Q_sp target=speaker không giới hạn | questions=[Q_sub,Q_sp] | Q_sub bị bỏ qua (không có submission); Q_sp vẫn xét: không answer -> trả về [Q_sp] | Đúng như kết quả mong đợi | Pass |
| U025-BB-08 | Biên | speaker_submissions: 1 (P2); Answer: P3 | 1 submission S1, Q_sub không giới hạn, không có Answer | questions=[Q_sub] | Trả về [Q_sub] | Đúng như kết quả mong đợi | Pass |
| U025-BB-09 | Cận biên | speaker_submissions: 2 (P2) | S1 trả lời Q_sub, S2 không | questions=[Q_sub] | Trả về [Q_sub] đúng 1 lần (break sau lần thiếu đầu tiên) | Đúng như kết quả mong đợi | Pass |
