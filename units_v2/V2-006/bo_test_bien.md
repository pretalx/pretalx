# U013 · `WriteSessionMailForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U013_WriteSessionMailForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U013-BB-05 | Biên | submissions: 1 code; has_filters P2 | sub B code='ABC' speaker S3 | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-06 | Biên | speakers: 1 | - | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-07 | Biên | schedule P2: 1 slot visible | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | Pass |
| U013-BB-08 | Cận biên | schedule P2: 2 slot | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | Pass |
