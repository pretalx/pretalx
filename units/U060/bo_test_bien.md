# U060 · `AnswerViewSet.perform_create` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/views/question.py` (dòng 285–323)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U060_AnswerViewSet_perform_create.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U060-BB-06 | Biên | variant: P1; options: P1 / 0 | Question CHOICES | options=[] | save_answer value=None | Đúng như kết quả mong đợi | Pass |
| U060-BB-07 | Cận biên | variant: P1; options: P2 / 1 | Question CHOICES | options=[o1] | save_answer value=o1 | Đúng như kết quả mong đợi | Pass |
| U060-BB-08 | Cận biên | variant: P1; options: P3 / 2 | Question CHOICES | options=[o1,o2] | save_answer value=o1 (lấy phần tử đầu, bỏ o2) [NGHI LỖI: CHOICES nhận nhiều option nhưng bỏ qua im lặng thay vì báo lỗi] | XFAIL (NGHI LỖI: CHOICES nhận nhiều option nhưng bỏ qua im lặng thay vì báo lỗi) | XFAIL |
