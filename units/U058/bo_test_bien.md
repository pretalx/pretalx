# U058 · `apply_uploaded_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 42–90)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U058_apply_uploaded_options.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U058-BB-07 | Biên | options: 1 phần tử (P2) | question không có option | options=['Only'], replace=False | Tạo 1 AnswerOption 'Only' position=1 | Đúng như kết quả mong đợi | Pass |
| U058-BB-08 | Cận biên | options: 2 phần tử (P2) | question không có option | options=['A','B'], replace=False | Tạo 2 AnswerOption: A position=1, B position=2 | Đúng như kết quả mong đợi | Pass |
